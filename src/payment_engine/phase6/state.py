"""Controlled state transition helper."""
from enum import Enum
class TransactionState(str, Enum):
    RECEIVED='RECEIVED'; PARSED='PARSED'; VALIDATED='VALIDATED'; REJECTED='REJECTED'; PROCESSING='PROCESSING'; COMPLETED='COMPLETED'; FAILED='FAILED'
_TRANSITIONS = {
 TransactionState.RECEIVED:{TransactionState.PARSED,TransactionState.REJECTED,TransactionState.FAILED},
 TransactionState.PARSED:{TransactionState.VALIDATED,TransactionState.REJECTED,TransactionState.FAILED},
 TransactionState.VALIDATED:{TransactionState.PROCESSING,TransactionState.REJECTED,TransactionState.FAILED},
 TransactionState.PROCESSING:{TransactionState.COMPLETED,TransactionState.FAILED},
 TransactionState.REJECTED:set(),TransactionState.COMPLETED:set(),TransactionState.FAILED:set(),
}
def transition(current, target):
    current = TransactionState(current); target = TransactionState(target)
    if target not in _TRANSITIONS[current]:
        raise ValueError(f'Invalid state transition: {current.value} -> {target.value}')
    return target

def allowed_transitions(state):
    state = TransactionState(state)
    return sorted(item.value for item in _TRANSITIONS[state])
