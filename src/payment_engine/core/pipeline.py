from dataclasses import dataclass
from typing import Callable, Any

from payment_engine.models import CanonicalTransaction
from payment_engine.validation import validate_transaction


@dataclass
class ProcessingResult:
    success: bool
    transaction: CanonicalTransaction | None
    errors: list[str]

    def to_dict(self):
        return {
            "success": self.success,
            "transaction": (
                self.transaction.to_dict()
                if self.transaction is not None
                else None
            ),
            "errors": list(self.errors),
        }


class ProcessingPipeline:
    """
    Parser-agnostic pipeline.

    A Phase 1 parser can be injected as a callable. This keeps the
    pipeline independent from XML and MT103 parsing implementations.
    """

    def __init__(self, parser: Callable[[Any], CanonicalTransaction]):
        self.parser = parser

    def process(self, raw_input: Any) -> ProcessingResult:
        try:
            tx = self.parser(raw_input)
        except Exception as exc:
            return ProcessingResult(
                success=False,
                transaction=None,
                errors=[f"parse_error: {type(exc).__name__}: {exc}"],
            )

        if not isinstance(tx, CanonicalTransaction):
            return ProcessingResult(
                success=False,
                transaction=None,
                errors=["parser must return CanonicalTransaction"],
            )

        errors = validate_transaction(tx)

        if errors:
            tx.status = "REJECTED"
            return ProcessingResult(
                success=False,
                transaction=tx,
                errors=errors,
            )

        tx.status = "VALIDATED"
        return ProcessingResult(
            success=True,
            transaction=tx,
            errors=[],
        )
