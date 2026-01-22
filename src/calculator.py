import time

class Calculator:
    def add(self, a, b):
        return a + b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Division par zero")
        return a / b
    
    def slow_calculation(self):
        time.sleep(0.5) # Simule un test lent
        return True