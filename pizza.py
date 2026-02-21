from abc import ABC, abstractmethod
from typing import List
from ingredients import Dough, Sauce, Veggie, Cheese, Pepperoni, Clams
from pizza_ingredient_factory import PizzaIngredientFactory


class Pizza(ABC):
    def __init__(self, ingredientFactory: PizzaIngredientFactory):
        self.dough: Dough | None = None
        self.sauce: Sauce | None = None
        self.veggies: List[Veggie] | None = None
        self.cheese: Cheese | None = None
        self.pepperoni: Pepperoni | None = None
        self.clams: Clams | None = None

        self.ingredientFactory = ingredientFactory

    def bake(self):
        print("Baking the pizza")

    def cut(self):
        print("Cutting the pizza")

    def box(self):
        print("Boxing the pizza")

    @abstractmethod
    def prepare(self):
        pass

    def __repr__(self):
        return f"Dough={self.dough}, Sauce={self.sauce}, Veggies={self.veggies}, Cheese={self.cheese}, Pepperoni={self.pepperoni}, Clams={self.clams}"


class CheesePizza(Pizza):
    def prepare(self):
        self.dough = self.ingredientFactory.createDough()
        self.sauce = self.ingredientFactory.createSauce()
        self.cheese = self.ingredientFactory.createCheese()


class ClamPizza(Pizza):
    def prepare(self):
        self.dough = self.ingredientFactory.createDough()
        self.sauce = self.ingredientFactory.createSauce()
        self.cheese = self.ingredientFactory.createCheese()
        self.clams = self.ingredientFactory.createClam()


class VeggiePizza(Pizza):
    def prepare(self):
        self.dough = self.ingredientFactory.createDough()
        self.sauce = self.ingredientFactory.createSauce()
        self.cheese = self.ingredientFactory.createCheese()
        self.veggies = self.ingredientFactory.createVeggies()


class PepperoniPizza(Pizza):
    def prepare(self):
        self.dough = self.ingredientFactory.createDough()
        self.sauce = self.ingredientFactory.createSauce()
        self.cheese = self.ingredientFactory.createCheese()
        self.veggies = self.ingredientFactory.createVeggies()
        self.pepperoni = self.ingredientFactory.createPepperoni()
