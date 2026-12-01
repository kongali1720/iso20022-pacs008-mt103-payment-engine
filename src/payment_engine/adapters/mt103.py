from payment_engine.adapters.base import BaseTransactionAdapter


class MT103Adapter(BaseTransactionAdapter):
    source_format = "MT103"
