import pytest
import allure
from src.calculator import Calculator

@pytest.fixture
def calculator():
    return Calculator()

@allure.feature("Basics")
class TestCalculator:
    
    @allure.story("Addition")
    @allure.severity("CRITICAL")
    def test_add(self, calculator):
        assert calculator.add(2, 3) == 5

    @allure.story("Division")
    def test_divide(self, calculator):
        assert calculator.divide(10, 2) == 5