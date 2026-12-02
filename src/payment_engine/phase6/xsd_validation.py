"""Optional local XSD validation for synthetic PACS.008 XML analysis."""

from pathlib import Path
from urllib.parse import urlsplit

from .xml_parser import parse_xml_message


class XSDValidationError(ValueError):
    """Raised when an XSD cannot be loaded or compiled safely."""


_XSD_NAMESPACE = "http://www.w3.org/2001/XMLSchema"
_XSD_SCHEMA_TAG = f"{{{_XSD_NAMESPACE}}}schema"

_EXTERNAL_SCHEMA_TAGS = {
    f"{{{_XSD_NAMESPACE}}}include",
    f"{{{_XSD_NAMESPACE}}}import",
    f"{{{_XSD_NAMESPACE}}}redefine",
    f"{{{_XSD_NAMESPACE}}}override",
}


def _reject_declarations(data: bytes, label: str) -> None:
    upper = data.upper()

    if b"<!DOCTYPE" in upper or b"<!ENTITY" in upper:
        raise XSDValidationError(
            f"{label} must not contain DOCTYPE or ENTITY declarations"
        )


def _error_details(error_log):
    return [
        {
            "line": entry.line,
            "column": entry.column,
            "level": entry.level_name,
            "domain": entry.domain_name,
            "type": entry.type_name,
            "message": entry.message,
        }
        for entry in error_log
    ]


def _safe_local_reference(schema_dir: Path, location: str) -> Path:
    parsed = urlsplit(location)

    if parsed.scheme or parsed.netloc or parsed.query or parsed.fragment:
        raise XSDValidationError(
            f"Remote XSD imports/includes or URI-based references are not allowed: {location}"
        )

    if (
        not location
        or location.startswith(("/", "\\"))
        or "\\" in location
    ):
        raise XSDValidationError(
            f"XSD references must be relative local paths: {location}"
        )

    candidate = (schema_dir / location).resolve()

    if not candidate.is_relative_to(schema_dir):
        raise XSDValidationError(
            f"XSD reference escapes the schema directory: {location}"
        )

    if not candidate.is_file():
        raise XSDValidationError(
            f"Local XSD dependency not found: {location}"
        )

    return candidate


def _parse_schema_tree(schema_path, schema_dir, etree, max_bytes):
    visited = set()

    def visit(path):
        path = path.resolve()

        if path in visited:
            return None

        if not path.is_relative_to(schema_dir):
            raise XSDValidationError(
                f"XSD dependency is outside schema directory: {path}"
            )

        try:
            data = path.read_bytes()
        except OSError as exc:
            raise XSDValidationError(
                f"Unable to read XSD file {path}: {exc}"
            ) from exc

        if len(data) > max_bytes:
            raise XSDValidationError(
                f"XSD file exceeds {max_bytes} bytes: {path.name}"
            )

        _reject_declarations(data, f"XSD file {path.name}")

        parser = etree.XMLParser(
            resolve_entities=False,
            load_dtd=False,
            no_network=True,
            huge_tree=False,
            recover=False,
        )

        try:
            document = etree.parse(str(path), parser)
        except etree.LxmlError as exc:
            raise XSDValidationError(
                f"Unable to parse XSD {path.name}: {exc}"
            ) from exc

        root = document.getroot()

        if root.tag != _XSD_SCHEMA_TAG:
            raise XSDValidationError(
                "XSD document root must be "
                "{http://www.w3.org/2001/XMLSchema}schema"
            )

        visited.add(path)

        for node in root.iter():
            if node.tag in _EXTERNAL_SCHEMA_TAGS:
                location = node.get("schemaLocation")

                if location:
                    dependency = _safe_local_reference(
                        schema_dir, location
                    )
                    visit(dependency)

        if path == schema_path:
            return document

        return None

    return visit(schema_path)


def validate_xml_against_xsd(
    xml_text: str,
    xsd_path: str,
    *,
    max_bytes: int = 2_000_000,
) -> dict:
    """Validate XML against a local XSD or controlled local XSD package."""

    # Reuse Phase 6 input type, byte-limit, malformed XML,
    # and DTD/entity protections.
    parse_xml_message(xml_text, max_bytes=max_bytes)

    try:
        schema_path = Path(xsd_path).expanduser().resolve()
    except TypeError as exc:
        raise XSDValidationError(
            "xsd_path must be a local filesystem path"
        ) from exc

    if not schema_path.is_file():
        raise XSDValidationError(
            f"XSD file not found: {schema_path}"
        )

    try:
        from lxml import etree
    except ImportError as exc:
        raise XSDValidationError(
            "XSD validation requires optional dependency lxml; "
            "install with: python -m pip install 'lxml>=5.3,<7'"
        ) from exc

    schema_dir = schema_path.parent.resolve()

    schema_document = _parse_schema_tree(
        schema_path,
        schema_dir,
        etree,
        max_bytes,
    )

    try:
        compiled_schema = etree.XMLSchema(schema_document)
    except etree.LxmlError as exc:
        details = _error_details(
            getattr(exc, "error_log", [])
        )
        message = (
            details[0]["message"]
            if details
            else str(exc)
        )

        raise XSDValidationError(
            f"Unable to compile XSD: {message}"
        ) from exc

    parser = etree.XMLParser(
        resolve_entities=False,
        load_dtd=False,
        no_network=True,
        huge_tree=False,
        recover=False,
    )

    try:
        document = etree.fromstring(
            xml_text.encode("utf-8"),
            parser=parser,
        )
    except etree.LxmlError as exc:
        raise XSDValidationError(
            f"Unable to parse XML for XSD validation: {exc}"
        ) from exc

    valid = compiled_schema.validate(document)

    issues = (
        []
        if valid
        else _error_details(compiled_schema.error_log)
    )

    schema_root = schema_document.getroot()

    return {
        "valid": bool(valid),
        "schema_file": schema_path.name,
        "target_namespace": schema_root.get("targetNamespace"),
        "issues": issues,
    }
