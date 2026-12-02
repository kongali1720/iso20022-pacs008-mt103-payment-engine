from pathlib import Path
import json

import pytest
import payment_engine.phase6.cli as phase6_cli

from payment_engine.phase6.cli import main
from payment_engine.phase6.xml_parser import XMLMessageError
from payment_engine.phase6.xsd_validation import (
    XSDValidationError,
    validate_xml_against_xsd,
)


MINIMAL_XSD = """<?xml version="1.0" encoding="UTF-8"?>
<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
  <xs:element name="Document">
    <xs:complexType>
      <xs:sequence>
        <xs:element name="MessageId" type="xs:string"/>
        <xs:element name="InstdAmt">
          <xs:complexType>
            <xs:simpleContent>
              <xs:extension base="xs:decimal">
                <xs:attribute name="Ccy" type="xs:string" use="required"/>
              </xs:extension>
            </xs:simpleContent>
          </xs:complexType>
        </xs:element>
      </xs:sequence>
    </xs:complexType>
  </xs:element>
</xs:schema>
"""


def write_schema(tmp_path: Path, content: str = MINIMAL_XSD) -> Path:
    schema = tmp_path / "minimal.xsd"
    schema.write_text(content, encoding="utf-8")
    return schema


def test_xsd_accepts_schema_valid_xml(tmp_path):
    schema = write_schema(tmp_path)
    result = validate_xml_against_xsd(
        "<Document><MessageId>MSG-001</MessageId><InstdAmt Ccy=\"USD\">10.00</InstdAmt></Document>",
        schema,
    )
    assert result["valid"] is True
    assert result["schema_file"] == "minimal.xsd"
    assert result["issues"] == []


def test_xsd_reports_schema_invalid_xml(tmp_path):
    schema = write_schema(tmp_path)
    result = validate_xml_against_xsd("<Document/>", schema)
    assert result["valid"] is False
    assert result["issues"]
    assert result["issues"][0]["message"]


def test_xsd_rejects_missing_schema(tmp_path):
    with pytest.raises(XSDValidationError, match="not found"):
        validate_xml_against_xsd("<Document/>", tmp_path / "missing.xsd")


def test_xsd_rejects_non_schema_document(tmp_path):
    schema = write_schema(tmp_path, "<not-a-schema/>")
    with pytest.raises(XSDValidationError, match="root must be"):
        validate_xml_against_xsd("<Document/>", schema)


def test_xsd_rejects_external_schema_imports(tmp_path):
    schema_text = MINIMAL_XSD.replace(
        '<xs:element name="Document">',
        '<xs:import namespace="urn:external" schemaLocation="https://example.invalid/external.xsd"/>'
        '<xs:element name="Document">',
    )
    schema = write_schema(tmp_path, schema_text)
    with pytest.raises(XSDValidationError, match="imports/includes"):
        validate_xml_against_xsd("<Document/>", schema)


def test_xsd_rejects_doctype_in_schema(tmp_path):
    schema = write_schema(
        tmp_path,
        '<!DOCTYPE schema [<!ENTITY x "bad">]><xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"/>',
    )
    with pytest.raises(XSDValidationError, match="DOCTYPE or ENTITY"):
        validate_xml_against_xsd("<Document/>", schema)


def test_xsd_xml_uses_existing_dtd_protection(tmp_path):
    schema = write_schema(tmp_path)
    with pytest.raises(XMLMessageError, match="DOCTYPE/entity"):
        validate_xml_against_xsd('<!DOCTYPE Document><Document/>', schema)


def test_xsd_cli_records_validation_result(tmp_path, capsys):
    schema = write_schema(tmp_path)
    xml_file = tmp_path / "valid.xml"
    xml_file.write_text("<Document><MessageId>MSG-001</MessageId><InstdAmt Ccy=\"USD\">10.00</InstdAmt></Document>", encoding="utf-8")

    exit_code = main([
        "--format", "PACS008",
        "--input", str(xml_file),
        "--xsd", str(schema),
    ])
    output = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert output["metadata"]["xsd_validation"]["valid"] is True
    assert output["summary"]["issue_count"] == 0


def test_xsd_cli_returns_two_for_schema_invalid_xml(tmp_path, capsys):
    schema = write_schema(tmp_path)
    xml_file = tmp_path / "invalid.xml"
    xml_file.write_text("<Document/>", encoding="utf-8")

    exit_code = main([
        "--format", "PACS008",
        "--input", str(xml_file),
        "--xsd", str(schema),
    ])
    output = json.loads(capsys.readouterr().out)

    assert exit_code == 2
    assert output["metadata"]["xsd_validation"]["valid"] is False
    assert output["summary"]["issue_count"] > 0


def test_xsd_cli_rejects_mt103_format(tmp_path):
    with pytest.raises(SystemExit) as exc:
        main(["--format", "MT103", "--input", "unused.fin", "--xsd", str(tmp_path / "unused.xsd")])
    assert exc.value.code == 2


def test_xsd_accepts_local_include(tmp_path):
    common = tmp_path / "common.xsd"
    common.write_text(
        """<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
          <xs:simpleType name="ShortText">
            <xs:restriction base="xs:string">
              <xs:maxLength value="20"/>
            </xs:restriction>
          </xs:simpleType>
        </xs:schema>""",
        encoding="utf-8",
    )

    main_schema = tmp_path / "main.xsd"
    main_schema.write_text(
        """<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
          <xs:include schemaLocation="common.xsd"/>
          <xs:element name="Document" type="ShortText"/>
        </xs:schema>""",
        encoding="utf-8",
    )

    result = validate_xml_against_xsd(
        "<Document>LOCAL-TEST</Document>",
        main_schema,
    )
    assert result["valid"] is True


def test_xsd_rejects_remote_import(tmp_path):
    schema = write_schema(
        tmp_path,
        """<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
          <xs:import namespace="urn:remote"
            schemaLocation="https://example.invalid/remote.xsd"/>
        </xs:schema>""",
    )

    with pytest.raises(XSDValidationError, match="Remote"):
        validate_xml_against_xsd("<Document/>", schema)


def test_xsd_rejects_path_traversal(tmp_path):
    schema_dir = tmp_path / "schema"
    schema_dir.mkdir()

    outside = tmp_path / "outside.xsd"
    outside.write_text(
        '<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema"/>',
        encoding="utf-8",
    )

    schema = write_schema(
        schema_dir,
        """<xs:schema xmlns:xs="http://www.w3.org/2001/XMLSchema">
          <xs:include schemaLocation="../outside.xsd"/>
        </xs:schema>""",
    )

    with pytest.raises(XSDValidationError, match="escapes"):
        validate_xml_against_xsd("<Document/>", schema)


def test_cli_uses_named_xsd_profile(tmp_path, capsys, monkeypatch):
    schema = write_schema(tmp_path)
    monkeypatch.setitem(
        phase6_cli.XSD_PROFILE_PATHS,
        "iso-current-v14",
        schema,
    )

    xml_file = tmp_path / "profile-valid.xml"
    xml_file.write_text(
        '<Document><MessageId>MSG-001</MessageId>'
        '<InstdAmt Ccy="USD">10.00</InstdAmt></Document>',
        encoding="utf-8",
    )

    exit_code = phase6_cli.main([
        "--format", "PACS008",
        "--input", str(xml_file),
        "--xsd-profile", "iso-current-v14",
    ])

    output = json.loads(capsys.readouterr().out)

    assert exit_code == 0
    assert output["metadata"]["xsd_profile"] == "iso-current-v14"
    assert output["metadata"]["xsd_validation"]["valid"] is True
