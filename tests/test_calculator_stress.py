import pytest
import allure
from src.calculator import Calculator

@allure.feature("Stress")
class TestStress:
    
    @allure.story("Performance")
    def test_slow(self):
        calc = Calculator()
        assert calc.slow_calculation() is True

    @allure.story("Crash")
    @allure.severity("BLOCKER")
    def test_intentional_fail(self):
        """Ce test échoue volontairement pour le dashboard"""
        assert 1 == 2, "Ceci est un échec simulé"