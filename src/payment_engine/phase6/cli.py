"""Phase 6 helper CLI; independent of the legacy CLI contract."""
import argparse
import json
from pathlib import Path
from .xml_parser import parse_xml_message, find_first_text
from .mt103 import parse_mt103_fields, first_field, parse_32a, parse_party_from_fields
from .schema import NormalizedRecord
from .validation import validate_record
from .reporting import build_report, write_json_report
from .xsd_validation import validate_xml_against_xsd


def main(argv=None):
    parser = argparse.ArgumentParser(description='Phase 6 synthetic payment message analysis')
    parser.add_argument('--format', choices=('PACS008', 'MT103'), required=True)
    parser.add_argument('--input', required=True)
    parser.add_argument('--output', help='Optional JSON report path')
    parser.add_argument('--xsd', help='Optional local XSD file for PACS.008 validation')
    args = parser.parse_args(argv)
    if args.xsd and args.format != 'PACS008':
        parser.error('--xsd can only be used with --format PACS008')
    path = Path(args.input)
    if not path.is_file():
        parser.error(f'Input file not found: {path}')
    try:
        raw = path.read_text(encoding='utf-8')
        metadata = {'input_format': args.format, 'input_file': path.name}
        xsd_result = None
        if args.format == 'PACS008':
            if args.xsd:
                xsd_result = validate_xml_against_xsd(raw, args.xsd)
                metadata['xsd_validation'] = xsd_result
            parsed = parse_xml_message(raw)
            root = parsed['root']
            amount_node = next((n for n in root.iter() if n.tag.rsplit('}', 1)[-1] in {'InstdAmt', 'IntrBkSttlmAmt'}), None)
            amount = (amount_node.text or '').strip() if amount_node is not None else None
            currency = amount_node.attrib.get('Ccy') if amount_node is not None else None
            record = NormalizedRecord(source_format='PACS008', message_type='PACS.008', message_id=find_first_text(root, ['MsgId']), transaction_id=find_first_text(root, ['TxId']), end_to_end_id=find_first_text(root, ['EndToEndId']), amount=amount, currency=currency)
        else:
            fields = parse_mt103_fields(raw)
            f32 = parse_32a(first_field(fields, '32A'))
            debtor = parse_party_from_fields(fields, '50K', '50F', '50A')
            creditor = parse_party_from_fields(fields, '59', '59A', '59F')
            record = NormalizedRecord(source_format='MT103', message_type='MT103', message_id=first_field(fields, '20'), transaction_id=first_field(fields, '21'), amount=f32.get('amount') if f32 else None, currency=f32.get('currency') if f32 else None, debtor_name=debtor['name'], creditor_name=creditor['name'])
        issues = validate_record(record)
        if xsd_result is not None and not xsd_result['valid']:
            issues.extend(
                {
                    'rule_id': 'P6-XSD-001',
                    'severity': 'ERROR',
                    'message': item['message'],
                    'field': 'xml',
                }
                for item in xsd_result['issues']
            )
        report = build_report(records=[record], issues=issues, metadata=metadata)
        if args.output:
            write_json_report(report, args.output)
        print(json.dumps(report, indent=2, default=str))
        return 0 if not issues else 2
    except (OSError, UnicodeError, ValueError) as exc:
        print(f'phase6_cli_error: {type(exc).__name__}: {exc}')
        return 2

if __name__ == '__main__':
    raise SystemExit(main())
