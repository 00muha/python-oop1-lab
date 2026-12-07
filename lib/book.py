#!/usr/bin/env python3

class Book:
    """A book with a title and a validated page count."""

    def __init__(self, title, page_count):
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Print the response for turning to the next page."""
        print("Flipping the page...wow, you read fast!")
