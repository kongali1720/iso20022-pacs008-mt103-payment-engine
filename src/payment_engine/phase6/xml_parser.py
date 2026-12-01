"""Namespace-aware defensive XML helpers; no payment execution."""
from xml.etree import ElementTree as ET


class XMLMessageError(ValueError):
    pass

def local_name(tag: str) -> str:
    return tag.rsplit('}', 1)[-1]

def parse_xml_message(xml_text: str, *, max_bytes: int = 2_000_000):
    if not isinstance(xml_text, str):
        raise XMLMessageError('XML input must be text')
    if len(xml_text.encode('utf-8')) > max_bytes:
        raise XMLMessageError(f'XML input exceeds {max_bytes} bytes')
    if '<!DOCTYPE' in xml_text.upper() or '<!ENTITY' in xml_text.upper():
        raise XMLMessageError('DOCTYPE/entity declarations are not accepted')
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as exc:
        raise XMLMessageError(f'Invalid XML: {exc}') from exc
    return {
        'root_tag': local_name(root.tag),
        'namespace': root.tag[1:].split('}', 1)[0] if root.tag.startswith('{') else None,
        'elements': [local_name(node.tag) for node in root.iter()],
        'root': root,
    }

def find_first_text(root, names):
    wanted = set(names)
    for node in root.iter():
        if local_name(node.tag) in wanted and (node.text or '').strip():
            return (node.text or '').strip()
    return None
