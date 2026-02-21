from store import ChicagoPizzaStore, NYPizzaStore, PizzaStore


if __name__ == "__main__":
    ny_pizza_store = NYPizzaStore()
    chicago_pizza_store = ChicagoPizzaStore()

    print("\nOrdering a CHEESE PIZZA:\n")
    print("From a NY Pizza Store:")
    pizza = ny_pizza_store.orderPizza("cheese")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))

    print("\nFrom a Chicago Pizza Store:")
    pizza = chicago_pizza_store.orderPizza("cheese")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))

    print("\nOrdering a CLAM PIZZA:\n")
    print("From a NY Pizza Store:")
    pizza = ny_pizza_store.orderPizza("clam")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))

    print("\nFrom a Chicago Pizza Store:")
    pizza = chicago_pizza_store.orderPizza("clam")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))

    print("\nOrdering a VEGGIE PIZZA:\n")
    print("From a NY Pizza Store:")
    pizza = ny_pizza_store.orderPizza("veggie")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))

    print("\nFrom a Chicago Pizza Store:")
    pizza = chicago_pizza_store.orderPizza("veggie")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))

    print("\nOrdering a PEPPERONI PIZZA:\n")
    print("From a NY Pizza Store:")
    pizza = ny_pizza_store.orderPizza("pepperoni")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))

    print("\nFrom a Chicago Pizza Store:")
    pizza = chicago_pizza_store.orderPizza("pepperoni")
    print("Details of the pizza:")
    print(pizza)
    print(type(pizza))
