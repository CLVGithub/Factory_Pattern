from abc import ABC, abstractmethod
from ingredients import (
    Dough,
    FreshClams,
    FrozenClams,
    MarinaraSauce,
    MozzarellaCheese,
    Mushroom,
    Onion,
    PlumTomatoSauce,
    RedPepper,
    ReggianoCheese,
    Sauce,
    Cheese,
    Clams,
    SlicedPepperoni,
    Spinach,
    ThickCrustDough,
    ThinCrustDough,
    Veggie,
    Garlic,
    Pepperoni,
)
from typing import List


class PizzaIngredientFactory(ABC):
    @abstractmethod
    # def createDough(self) -> Dough  | None: # TODO:  See if you can make it return None optionally, so you can implement the createPepperoni method
    def createDough(self) -> Dough:
        pass

    @abstractmethod
    def createSauce(self) -> Sauce:
        pass

    @abstractmethod
    def createCheese(self) -> Cheese:
        pass

    @abstractmethod
    def createClam(self) -> Clams:
        pass

    @abstractmethod
    def createVeggies(self) -> List[Veggie]:
        pass

    @abstractmethod
    def createPepperoni(self) -> Pepperoni:
        pass


class NYPizzaIngredientFactory(PizzaIngredientFactory):
    def createDough(self) -> Dough:
        return ThinCrustDough()

    def createSauce(self) -> Sauce:
        return MarinaraSauce()

    def createCheese(self) -> Cheese:
        return ReggianoCheese()

    def createVeggies(self) -> List[Veggie]:
        return [Garlic(), Onion(), Mushroom(), RedPepper()]

    def createClam(self) -> Clams:
        return FreshClams()

    def createPepperoni(self) -> Pepperoni:
        return SlicedPepperoni()


class ChicagoPizzaIngredientFactory(PizzaIngredientFactory):
    def createDough(self) -> Dough:
        return ThickCrustDough()

    def createSauce(self) -> Sauce:
        return PlumTomatoSauce()

    def createCheese(self) -> Cheese:
        return MozzarellaCheese()

    def createClam(self) -> Clams:
        return FrozenClams()

    def createVeggies(self) -> List[Veggie]:
        return [Onion(), Mushroom(), Spinach()]

    def createPepperoni(self) -> Pepperoni:
        return SlicedPepperoni()
