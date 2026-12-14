# SPDX-License-Identifier: MIT
"""Concept logic only. No forces, gust speeds or dynamics."""
from enum import Enum, auto

class State(Enum):
    ARMED_CLOSED = auto()
    OPEN = auto()
    TRIPPED_CLOSED = auto()
    FAULT_NOT_CLOSED = auto()

def step(state, *, hot=False, overload=False, manual_reset=False,
         latch_ok=True, return_ok=True):
    if state is State.FAULT_NOT_CLOSED:
        return state
    if state is State.TRIPPED_CLOSED:
        if manual_reset and not hot and not overload and latch_ok and return_ok:
            return State.ARMED_CLOSED
        return state
    if overload:
        if state is State.OPEN and (not latch_ok or not return_ok):
            return State.FAULT_NOT_CLOSED
        return State.TRIPPED_CLOSED
    if state is State.OPEN and not hot and not return_ok:
        return State.FAULT_NOT_CLOSED
    return State.OPEN if hot else State.ARMED_CLOSED
