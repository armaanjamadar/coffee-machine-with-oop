from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine
from art import Logo

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine = MoneyMachine()

print(Logo)
while True:
    options = menu.get_items()
    user_request = input(f"What would you like? ({options}): ")
    if user_request == "off":
        break
    elif user_request == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        menu_item = menu.find_drink(user_request)
        if menu_item is not None:
            if coffee_maker.is_resource_sufficient(menu_item):
                if money_machine.make_payment(menu_item.cost):
                    coffee_maker.make_coffee(menu_item)