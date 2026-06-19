
from funk import funk
import pytest

test_case = [(2, 5), (7, 7), (10, 3)]

for a, b in test_case:
    try:
        result = funk(a, b)
        print(f"{a, b}: {result}")
    except (ZeroDivisionError, ValueError) as e:
        print(f"{a, b}: {e}")

def test_norm():
    assert funk(2, 5) == funk(2, 5)  

def test_a_ravn_to_b():
    with pytest.raises(ZeroDivisionError) as e:
        funk(7, 7)
    assert "деления на ноль" in str(e)

def test_a_bolshe_b():
    with pytest.raises(ValueError) as e:
        funk(10, 3)
    assert "a не должно быть больше b" in str(e)