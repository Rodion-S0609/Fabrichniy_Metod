from abc import ABC, abstractmethod

class Coffee(ABC):
    """Абстрактный продукт: базовый класс для всех видов кофе"""
    @abstractmethod
    def get_recipe(self) -> str:
        pass

class Espresso(Coffee):
    def get_recipe(self) -> str:
        return "Крепкий черный кофе (30 мл)."

class Latte(Coffee):
    def get_recipe(self) -> str:
        return "Эспрессо с большим количеством вспененного молока."

class Cappuccino(Coffee):
    def get_recipe(self) -> str:
        return "Эспрессо с молоком и густой молочной пенкой."

class CoffeeShop(ABC):
    """
    Это и есть фабричный метод. 
    Сам класс не знает, какой кофе будет создан.
    """
    @abstractmethod
    def create_coffee(self) -> Coffee:
        pass

    def order_coffee(self):
        """Общая логика для всех кофеен"""
        coffee = self.create_coffee()
        print(f"Ваш заказ готов: {coffee.get_recipe()}")

class EspressoBar(CoffeeShop):
    def create_coffee(self) -> Coffee:
        return Espresso()

class LatteArtCafe(CoffeeShop):
    def create_coffee(self) -> Coffee:
        return Latte()

if __name__ == "__main__":
    shop = LatteArtCafe()
    shop.order_coffee()
    
    shop_2 = EspressoBar()
    shop_2.order_coffee()
