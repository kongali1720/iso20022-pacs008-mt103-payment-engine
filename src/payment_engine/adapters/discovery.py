import importlib

from payment_engine.adapters import PACS008Adapter, MT103Adapter
from payment_engine.adapters.base import ParserUnavailableError


PARSER_CANDIDATES = {
    "PACS008": (
        "parse_pacs008",
        "parse_pacs008_xml",
        "parse_pacs008_message",
        "parse_xml",
    ),
    "MT103": (
        "parse_mt103",
        "parse_mt103_text",
        "parse_mt103_message",
        "parse_swift",
    ),
}


def discover_parser(source_format):
    if source_format not in PARSER_CANDIDATES:
        raise ValueError(f"Unsupported source format: {source_format}")

    module = importlib.import_module("payment_engine.engine")

    for name in PARSER_CANDIDATES[source_format]:
        parser = getattr(module, name, None)
        if callable(parser):
            return parser

    raise ParserUnavailableError(
        f"No compatible {source_format} parser found in "
        "payment_engine.engine. Available parser candidates: "
        f"{', '.join(PARSER_CANDIDATES[source_format])}"
    )


def create_adapter(source_format):
    parser = discover_parser(source_format)

    if source_format == "PACS008":
        return PACS008Adapter(parser)

    if source_format == "MT103":
        return MT103Adapter(parser)

    raise ValueError(f"Unsupported source format: {source_format}")
