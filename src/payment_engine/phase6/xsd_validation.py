"""Optional local XSD validation for synthetic PACS.008 XML analysis.

Only caller-supplied, self-contained XSD files are accepted in this first
foundation. External schema imports/includes are deliberately not resolved.
"""
from pathlib import Path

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


def validate_xml_against_xsd(
    xml_text: str,
    xsd_path: str,
    *,
    max_bytes: int = 2_000_000,
) -> dict:
    """Validate XML against a caller-supplied local, single-file XSD.

    The normal Phase 6 XML safety and size checks run first. lxml is imported
    lazily, so the standard-library engine remains usable without the optional
    XSD dependency.
    """
    # Reuse Phase 6's type, size, well-formedness, and DTD/entity protections.
    parse_xml_message(xml_text, max_bytes=max_bytes)

    try:
        schema_path = Path(xsd_path)
    except TypeError as exc:
        raise XSDValidationError("xsd_path must be a local filesystem path") from exc

    if not schema_path.is_file():
        raise XSDValidationError(f"XSD file not found: {schema_path}")

    try:
        schema_bytes = schema_path.read_bytes()
    except OSError as exc:
        raise XSDValidationError(f"Unable to read XSD file: {exc}") from exc

    if len(schema_bytes) > max_bytes:
        raise XSDValidationError(f"XSD file exceeds {max_bytes} bytes")
    _reject_declarations(schema_bytes, "XSD file")

    try:
        from lxml import etree
    except ImportError as exc:
        raise XSDValidationError(
            "XSD validation requires optional dependency lxml; "
            "install it with: python -m pip install 'lxml>=5.3,<7'"
        ) from exc

    schema_parser = etree.XMLParser(
        resolve_entities=False,
        load_dtd=False,
        no_network=True,
        huge_tree=False,
        recover=False,
    )
    try:
        schema_root = etree.fromstring(schema_bytes, parser=schema_parser)
        if schema_root.tag != _XSD_SCHEMA_TAG:
            raise XSDValidationError(
                "XSD document root must be "
                "{http://www.w3.org/2001/XMLSchema}schema"
            )

        for node in schema_root.iter():
            if node.tag in _EXTERNAL_SCHEMA_TAGS and node.get("schemaLocation"):
                raise XSDValidationError(
                    "External XSD imports/includes are not supported yet; "
                    "provide a self-contained XSD file"
                )

        compiled_schema = etree.XMLSchema(schema_root)
    except XSDValidationError:
        raise
    except etree.LxmlError as exc:
        details = _error_details(getattr(exc, "error_log", []))
        message = details[0]["message"] if details else str(exc)
        raise XSDValidationError(f"Unable to compile XSD: {message}") from exc

    xml_bytes = xml_text.encode("utf-8")
    xml_parser = etree.XMLParser(
        resolve_entities=False,
        load_dtd=False,
        no_network=True,
        huge_tree=False,
        recover=False,
    )
    try:
        document = etree.fromstring(xml_bytes, parser=xml_parser)
    except etree.LxmlError as exc:
        raise XSDValidationError(f"Unable to parse XML for XSD validation: {exc}") from exc

    valid = compiled_schema.validate(document)
    issues = [] if valid else _error_details(compiled_schema.error_log)
    return {
        "valid": bool(valid),
        "schema_file": schema_path.name,
        "target_namespace": schema_root.get("targetNamespace"),
        "issues": issues,
    }
