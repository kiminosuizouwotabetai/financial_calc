import pytest
from calculator import (calculate_compound_interest, calculate_simple_interest, calculate_tax)

def test_simple_interest_calc():
    assert calculate_simple_interest(900, 3, 3) == 81
    assert calculate_simple_interest(800, 2, 10) == 160
    assert calculate_simple_interest(100, 100, 9999) == 999900

def test_simple_interest_nulls():
    assert calculate_simple_interest(0, 2, 10) == 0.0
    assert calculate_simple_interest(222, 0, 33) == 0.0
    assert calculate_simple_interest(333, 30, 0) == 0.0

def test_simple_interest_errors():
    pytest.raises(ValueError, calculate_simple_interest, -1, 2, 3)
    pytest.raises(ValueError, calculate_simple_interest, 222, -30, 3)
    pytest.raises(ValueError, calculate_simple_interest, 444, 10, -3)

def test_compound_interest_calc():
    assert calculate_compound_interest(1000, 10, 1, 1) == 1100.0
    assert calculate_compound_interest(100, 100, 1, 2) == 225.0
    assert calculate_compound_interest(1000, 10, 1, 1) == 1100.0

def test_compound_interest_nulls():
    assert calculate_compound_interest(0, 5, 2) == 0.0
    assert calculate_compound_interest(1000, 0, 2) == 1000.0
    assert calculate_compound_interest(1000, 5, 0) == 1000.0

def test_compound_interest_errors():
    pytest.raises(ValueError, calculate_compound_interest, -1000, 5, 2)
    pytest.raises(ValueError, calculate_compound_interest, 1000, 5, 2, 0)
    pytest.raises(ValueError, calculate_compound_interest, 1000, 5, 2, 1.5)

def test_calculate_tax():
    assert calculate_tax(8, 99) == 7.92
    assert calculate_tax(1000, 20) == 200.0
    assert calculate_tax(500, 13) == 65.0

def test_calculate_tax_nulls():
    assert calculate_tax(200, 0) == 0.0
    assert calculate_tax(0, 20) == 0.0
    assert calculate_tax(1000, 0) == 0.0

def test_calculate_tax_errors():
    pytest.raises(ValueError, calculate_tax, 1000, -1)
    pytest.raises(ValueError, calculate_tax, 1000, 101)
    pytest.raises(ValueError, calculate_tax, -500, 20)