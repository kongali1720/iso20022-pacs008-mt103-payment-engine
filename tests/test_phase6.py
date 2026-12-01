from decimal import Decimal
import pytest
from payment_engine.phase6.xml_parser import parse_xml_message, XMLMessageError, find_first_text
from payment_engine.phase6.mt103 import parse_mt103_fields, first_field, parse_32a
from payment_engine.phase6.schema import NormalizedRecord
from payment_engine.phase6.validation import validate_record
from payment_engine.phase6.state import TransactionState, transition, allowed_transitions
from payment_engine.phase6.audit import AuditTrail
from payment_engine.phase6.mapping import get_mapping_matrix
from payment_engine.phase6.reporting import build_report, write_json_report

def test_xml_namespace_parsing():
    data=parse_xml_message('<Doc xmlns="urn:test"><MsgId>X1</MsgId></Doc>')
    assert data['root_tag']=='Doc' and data['namespace']=='urn:test'
    assert find_first_text(data['root'],['MsgId'])=='X1'

def test_xml_rejects_malformed():
    with pytest.raises(XMLMessageError): parse_xml_message('<bad>')

def test_xml_rejects_doctype():
    with pytest.raises(XMLMessageError): parse_xml_message('<!DOCTYPE a><a/>')

def test_xml_size_limit():
    with pytest.raises(XMLMessageError): parse_xml_message('<a>long</a>',max_bytes=3)

def test_xml_input_type():
    with pytest.raises(XMLMessageError): parse_xml_message(b'<a/>')

def test_mt103_multiline_fields():
    f=parse_mt103_fields(':20:REF\n:32A:261201USD12,50\n:50K:/ACC\nAlice\n:59:/BEN\nBob')
    assert first_field(f,'20')=='REF' and f['50K'][0]=='/ACC\nAlice'

def test_mt103_duplicate_fields_preserved():
    assert parse_mt103_fields(':20:A\n:20:B')['20']==['A','B']

def test_mt103_empty_input():
    assert parse_mt103_fields('')=={}

def test_mt103_input_type():
    with pytest.raises(TypeError): parse_mt103_fields(None)

def test_32a_comma_amount():
    assert parse_32a('261201USD123,45')['amount']=='123.45'

def test_32a_invalid():
    assert parse_32a('not a field') is None

def test_32a_missing():
    assert parse_32a(None) is None

def test_valid_record():
    r=NormalizedRecord('MT103',amount='25.00',currency='USD')
    assert validate_record(r)==[]

def test_validation_missing_amount():
    r=NormalizedRecord('MT103',currency='USD')
    assert any(i.rule_id=='P6-002' for i in validate_record(r))

def test_validation_negative_amount():
    r=NormalizedRecord('MT103',amount='-1',currency='USD')
    assert any(i.rule_id=='P6-004' for i in validate_record(r))

def test_validation_invalid_currency():
    r=NormalizedRecord('MT103',amount='1',currency='US')
    assert any(i.rule_id=='P6-006' for i in validate_record(r))

def test_validation_nonfinite_amount():
    r=NormalizedRecord('MT103',amount='NaN',currency='USD')
    assert any(i.rule_id=='P6-003' for i in validate_record(r))

def test_validation_invalid_decimal():
    r=NormalizedRecord('MT103',amount='x',currency='USD')
    assert any(i.rule_id=='P6-005' for i in validate_record(r))

def test_state_transition_allowed():
    assert transition(TransactionState.RECEIVED,TransactionState.PARSED)==TransactionState.PARSED

def test_state_transition_disallowed():
    with pytest.raises(ValueError): transition(TransactionState.RECEIVED,TransactionState.COMPLETED)

def test_terminal_state():
    assert allowed_transitions(TransactionState.COMPLETED)==[]

def test_audit_append_and_filter():
    t=AuditTrail(); t.record('A','PARSED'); t.record('B','VALIDATED')
    assert len(t.events())==2 and len(t.events('A'))==1

def test_mapping_matrix_nonempty():
    m=get_mapping_matrix(); assert len(m)>=5 and all('canonical' in x for x in m)

def test_report_summary():
    r=build_report(records=[{'id':'1'}],issues=['issue'])
    assert r['summary']=={'record_count':1,'issue_count':1,'audit_event_count':0}

def test_json_report_write(tmp_path):
    p=write_json_report({'ok':True},tmp_path/'nested'/'report.json')
    assert p.exists() and 'true' in p.read_text().lower()
