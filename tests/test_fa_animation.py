"""Tests for finite automaton animation logic without rendering."""

import unittest
from unittest.mock import MagicMock, patch

from automata.base.utils import _missing_animation_imports
from automata.fa.nfa import NFA


@unittest.skipIf(_missing_animation_imports, "animation extras not available")
class TestNFAAnimation(unittest.TestCase):
    def test_missing_outgoing_transitions(self) -> None:
        """A terminal state may be absent from the transition dictionary."""
        from automata.fa.animation import _NFAAnimation

        nfa = NFA(
            states={"q0", "q1"},
            input_symbols={"a"},
            transitions={"q0": {"a": {"q1"}}},
            initial_state="q0",
            final_states={"q1"},
        )
        for word, expected in (("a", True), ("aa", False)):
            with self.subTest(word=word):
                scene = MagicMock()
                scene.nfa = nfa
                scene.input_str = word
                with patch("automata.fa.animation.Animate"):
                    _NFAAnimation.construct(scene)
                self.assertEqual(nfa.accepts_input(word), expected)
                scene.input_symbols.show_result.assert_called_once_with(expected)
