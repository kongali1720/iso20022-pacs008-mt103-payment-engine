from payment_engine.adapters.base import BaseTransactionAdapter


class PACS008Adapter(BaseTransactionAdapter):
    source_format = "PACS008"
