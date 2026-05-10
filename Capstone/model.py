class CalculatorModel:

    def __init__(self) -> None:
        self.result: float = 0.0

    # Input parsing

    @staticmethod
    def parse(value: str) -> float:
        
        stripped = value.strip()
        if stripped == "":
            raise ValueError("Input is empty.")
        return float(stripped)

    # Arithmetic operations

    def add(self, value: float) -> float:
        self.result += value
        return self.result

    def subtract(self, value: float) -> float:
        self.result -= value
        return self.result

    def reset(self) -> float:
        self.result = 0.0
        return self.result
