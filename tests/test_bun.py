import pytest
from praktikum.bun import Bun

class TestBun:
    @pytest.mark.parametrize('name, price', [
        ('black bun', 50.5),
        ('white bun', 30.0),
        ('', 0.0)
    ])
    def test_get_name_returns_correct_name(self, name, price):
        bun = Bun(name, price)
        assert bun.get_name() == name

    @pytest.mark.parametrize('name, price', [
        ('red bun', 45.9),
        ('black bun', 55.0),
        ('white bun', 65.99)
    ])
    def test_get_price_returns_correct_price(self, name, price):
        bun = Bun(name, price)
        assert bun.get_price() == price
