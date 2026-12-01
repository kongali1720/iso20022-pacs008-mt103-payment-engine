import json
from decimal import Decimal
import pytest
from payment_engine.phase6.mt103 import parse_32a, parse_party_field, parse_party_from_fields
from payment_engine.phase6.xml_parser import parse_xml_message, XMLMessageError
from payment_engine.phase6.cli import main


@pytest.mark.parametrize('value', ['261201USD12,50', '261201EUR1', '261201JPY1000'])
def test_32a_valid_values(value):
    assert parse_32a(value) is not None


def test_32a_invalid_calendar_date():
    assert parse_32a('991332USD1,00') is None


def test_32a_invalid_decimal_zero():
    parsed = parse_32a('261201USD0')
    assert parsed and Decimal(parsed['amount']) == 0


@pytest.mark.parametrize('value', ['261201USD1,2,3', '261201usd1,00', '261201US1,00', '261201USD', ''])
def test_32a_rejects_malformed(value):
    assert parse_32a(value) is None


def test_party_field_account_then_name():
    p = parse_party_field('/123456789\nAlice Example\nAddress line')
    assert p['account_or_identifier'] == '/123456789'
    assert p['name'] == 'Alice Example'
    assert len(p['lines']) == 3


def test_party_field_name_only():
    assert parse_party_field('Bob Example\nStreet')['name'] == 'Bob Example'


def test_party_field_none():
    assert parse_party_field(None) == {'account_or_identifier': None, 'name': None, 'lines': []}


def test_party_field_rejects_non_text():
    with pytest.raises(TypeError): parse_party_field(123)


def test_party_field_tag_priority():
    fields = {'50K': ['/ACC\nPrimary Name'], '50F': ['Fallback Name']}
    assert parse_party_from_fields(fields, '50K', '50F')['name'] == 'Primary Name'


@pytest.mark.parametrize('limit', [0, -1, True, 2.5, None])
def test_xml_rejects_invalid_byte_limit(limit):
    with pytest.raises(XMLMessageError): parse_xml_message('<a/>', max_bytes=limit)


def test_xml_utf8_byte_limit():
    with pytest.raises(XMLMessageError): parse_xml_message('<a>éé</a>', max_bytes=8)


def test_xml_entity_rejected_case_insensitive():
    with pytest.raises(XMLMessageError): parse_xml_message('<!entity x "y"><a/>')


def test_xml_valid_no_namespace():
    assert parse_xml_message('<a><b/></a>')['root_tag'] == 'a'


def test_cli_missing_input_returns_argparse_error():
    with pytest.raises(SystemExit) as exc: main(['--format', 'MT103', '--input', '/no/such/file'])
    assert exc.value.code == 2



def test_cli_invalid_xml_returns_two(tmp_path, capsys):
    f = tmp_path / 'bad.xml'; f.write_text('<bad>', encoding='utf-8')
    assert main(['--format', 'PACS008', '--input', str(f)]) == 2
    assert 'phase6_cli_error' in capsys.readouterr().out



def test_cli_mt103_report_and_output(tmp_path, capsys):
    f = tmp_path / 'message.fin'
    f.write_text(':20:REF123\n:32A:261201USD25,00\n:50K:/ACC1\nAlice\n:59:/ACC2\nBob', encoding='utf-8')
    output = tmp_path / 'out' / 'report.json'
    rc = main(['--format', 'MT103', '--input', str(f), '--output', str(output)])
    printed = json.loads(capsys.readouterr().out)
    saved = json.loads(output.read_text(encoding='utf-8'))
    assert rc == 0
    assert printed == saved
    assert printed['records'][0]['debtor_name'] == 'Alice'
    assert printed['records'][0]['creditor_name'] == 'Bob'
