# SPDX-License-Identifier: MIT
import itertools
import unittest
from shade_model import State as S, step

class ShadeTests(unittest.TestCase):
    def test_hot_opens(self): self.assertIs(step(S.ARMED_CLOSED, hot=True), S.OPEN)
    def test_cold_closes(self): self.assertIs(step(S.OPEN), S.ARMED_CLOSED)
    def test_hot_overload_has_priority(self):
        self.assertIs(step(S.OPEN, hot=True, overload=True), S.TRIPPED_CLOSED)
    def test_gust_ends_while_hot(self):
        self.assertIs(step(S.TRIPPED_CLOSED, hot=True), S.TRIPPED_CLOSED)
    def test_hot_reset_blocked(self):
        self.assertIs(step(S.TRIPPED_CLOSED, hot=True, manual_reset=True), S.TRIPPED_CLOSED)
    def test_cooling_is_not_reset(self): self.assertIs(step(S.TRIPPED_CLOSED), S.TRIPPED_CLOSED)
    def test_cold_manual_reset(self):
        self.assertIs(step(S.TRIPPED_CLOSED, manual_reset=True), S.ARMED_CLOSED)
    def test_loaded_reset_blocked(self):
        self.assertIs(step(S.TRIPPED_CLOSED, manual_reset=True, overload=True), S.TRIPPED_CLOSED)
    def test_jam_is_failure_not_safe(self):
        self.assertIs(step(S.OPEN, hot=True, overload=True, latch_ok=False), S.FAULT_NOT_CLOSED)
    def test_retraction_failure(self):
        self.assertIs(step(S.OPEN, hot=True, overload=True, return_ok=False), S.FAULT_NOT_CLOSED)
    def test_fault_is_latched(self):
        for hot, overload, reset in itertools.product((False,True), repeat=3):
            self.assertIs(step(S.FAULT_NOT_CLOSED, hot=hot, overload=overload,
                               manual_reset=reset), S.FAULT_NOT_CLOSED)
