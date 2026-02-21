from abc import ABC
from pizza import Pizza, CheesePizza, ClamPizza, VeggiePizza, PepperoniPizza
from pizza_ingredient_factory import (
    ChicagoPizzaIngredientFactory,
    NYPizzaIngredientFactory,
    PizzaIngredientFactory,
)


class PizzaStore(ABC):
    def __init__(self, ingredientFactory: PizzaIngredientFactory):
        self.ingredientFactory = ingredientFactory

    def orderPizza(self, pizza_type: str) -> Pizza:
        pizza = self.createPizza(pizza_type)

        pizza.prepare()
        pizza.bake()
        pizza.cut()
        pizza.box()

        return pizza

    def createPizza(self, pizza_type: str) -> Pizza:
        if pizza_type == "cheese":
            return CheesePizza(self.ingredientFactory)
        if pizza_type == "clam":
            return ClamPizza(self.ingredientFactory)
        if pizza_type == "veggie":
            return VeggiePizza(self.ingredientFactory)
        if pizza_type == "pepperoni":
            return PepperoniPizza(self.ingredientFactory)
        else:
            raise ValueError(f"Unknown pizza type: {pizza_type}")


class NYPizzaStore(PizzaStore):
    def __init__(self):
        super().__init__(NYPizzaIngredientFactory())


class ChicagoPizzaStore(PizzaStore):
    def __init__(self):
        super().__init__(ChicagoPizzaIngredientFactory())
