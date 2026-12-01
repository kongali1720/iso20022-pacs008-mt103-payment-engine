class PaymentEngineError(Exception):
    """Base exception for engine errors."""


class ParseError(PaymentEngineError):
    """Input parsing failed."""


class ValidationError(PaymentEngineError):
    """Transaction validation failed."""


class ProcessingError(PaymentEngineError):
    """Pipeline processing failed."""
