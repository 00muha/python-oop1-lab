#!/usr/bin/env python3

class Coffee:
    """A coffee whose size is validated and whose price can be tipped."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        self.size = size
        self.price = price

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Print a thank-you and add one unit to the coffee's price."""
        print("This coffee is great, here’s a tip!")
        self.price += 1
