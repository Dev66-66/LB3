from abc import ABC, abstractmethod


class PriceStrategy(ABC):
    @abstractmethod
    def calculate(self, price: float) -> float:
        pass


class NoDiscountStrategy(PriceStrategy):
    def calculate(self, price: float) -> float:
        return price


class DiscountStrategy(PriceStrategy):
    def calculate(self, price: float) -> float:
        return price * 0.9


class MarkupStrategy(PriceStrategy):
    def calculate(self, price: float) -> float:
        return price * 1.2


class PriceCalculator:
    def __init__(self, strategy: PriceStrategy):
        self.strategy = strategy

    def set_strategy(self, strategy: PriceStrategy):
        self.strategy = strategy

    def calculate_price(self, price: float) -> float:
        return self.strategy.calculate(base_price)


base_price = 100

calculator = PriceCalculator(NoDiscountStrategy())
print(f"Price without discount: {calculator.calculate_price(base_price)}")

calculator.set_strategy(DiscountStrategy())
print(f"Discounted price: {calculator.calculate_price(base_price)}")

calculator.set_strategy(MarkupStrategy())
print(f"The price with a margin: {calculator.calculate_price(base_price)}")