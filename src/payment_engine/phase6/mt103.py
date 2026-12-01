"""Extract MT103 field blocks from synthetic FIN text without claiming validation."""
import re
from datetime import datetime
from decimal import Decimal, InvalidOperation

FIELD_RE = re.compile(r'(?m)^:([0-9A-Z]{2,3}):')


def parse_mt103_fields(text: str):
    if not isinstance(text, str):
        raise TypeError('MT103 input must be text')
    matches = list(FIELD_RE.finditer(text))
    fields = {}
    for i, match in enumerate(matches):
        field = match.group(1)
        start = match.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        value = text[start:end].strip('\r\n ')
        fields.setdefault(field, []).append(value)
    return fields


def first_field(fields, *tags):
    for tag in tags:
        values = fields.get(tag)
        if values:
            return values[0]
    return None


def parse_32a(value):
    """Parse synthetic field 32A into date, currency and decimal amount."""
    if not value or not isinstance(value, str):
        return None
    match = re.fullmatch(r'(\d{6})([A-Z]{3})([0-9]+(?:,[0-9]+)?)', value.strip())
    if not match:
        return None
    date_text, currency, amount_text = match.groups()
    try:
        datetime.strptime(date_text, '%y%m%d')
        amount = Decimal(amount_text.replace(',', '.'))
    except (ValueError, InvalidOperation):
        return None
    if not amount.is_finite():
        return None
    return {'date_yyMMdd': date_text, 'currency': currency, 'amount': str(amount)}


def parse_party_field(value):
    """Return conservative party-name/account-line split from a synthetic field.


    This does not interpret BIC, national identifiers, or validate party formats.
    """
    if value is None:
        return {'account_or_identifier': None, 'name': None, 'lines': []}
    if not isinstance(value, str):
        raise TypeError('party field must be text or None')
    lines = [line.strip() for line in value.splitlines() if line.strip()]
    account = lines[0] if lines and lines[0].startswith('/') else None
    name_candidates = lines[1:] if account else lines
    name = next((line for line in name_candidates if not line.startswith('/')), None)
    return {'account_or_identifier': account, 'name': name, 'lines': lines}


def parse_party_from_fields(fields, *tags):
    return parse_party_field(first_field(fields, *tags))
