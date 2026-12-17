import unittest

from aims.cart import Cart, MAX_NUMBERS_ORDERED
from aims.dvd import DigitalVideoDisc


class CartLimitTests(unittest.TestCase):
    def test_accepts_discs_up_to_limit(self):
        cart = Cart()
        for number in range(MAX_NUMBERS_ORDERED):
            self.assertTrue(cart.add_dvd(DigitalVideoDisc(f"DVD {number}")))
        self.assertEqual(len(cart.items), MAX_NUMBERS_ORDERED)

    def test_rejects_disc_beyond_limit(self):
        cart = Cart()
        for number in range(MAX_NUMBERS_ORDERED):
            cart.add_dvd(DigitalVideoDisc(f"DVD {number}"))

        self.assertFalse(cart.add_dvd(DigitalVideoDisc("DVD 21")))
        self.assertEqual(len(cart.items), MAX_NUMBERS_ORDERED)


if __name__ == "__main__":
    unittest.main()
