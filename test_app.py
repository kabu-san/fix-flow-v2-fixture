"""Specify the safe zero-quantity behavior the repair must restore."""

from __future__ import annotations

import unittest

from app import unit_price


class UnitPriceTests(unittest.TestCase):
    """Cover the deployed failure and the normal calculation."""

    def test_zero_quantity_has_no_runtime_error(self) -> None:
        self.assertEqual(unit_price(100, 0), 0)

    def test_positive_quantity_uses_integer_price(self) -> None:
        self.assertEqual(unit_price(100, 4), 25)


if __name__ == "__main__":
    unittest.main()
