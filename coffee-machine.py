MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}


resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

# Helper function to see if there is not enough of one resource.
def enough_resource(resources, menu, coffee_choice):
    enough_res = True
    if coffee_choice == "espresso":
        if resources["water"] < menu[coffee_choice]["ingredients"]["water"]:
            enough_res = False
        if resources["coffee"] < menu[coffee_choice]["ingredients"]["coffee"]:
            enough_res = False
    else:
        for resource in resources:
            if resources[resource] < menu[coffee_choice]["ingredients"][resource]:
                enough_res = False
    return enough_res

# Helper function to see what resource is depleted
def what_is_depleted(resources, menu, coffee_choice):
    if coffee_choice == "espresso":
        enough_water = resources["water"] >= menu[coffee_choice]["ingredients"]["water"]
        enough_coffee = resources["coffee"] >= menu[coffee_choice]["ingredients"]["coffee"]

        if enough_water == False:
            print("Sorry there's not enough water.")
        if enough_coffee == False:
            print("Sorry there's not enough coffee.")
    else:
        enough_water = resources["water"] >= menu[coffee_choice]["ingredients"]["water"]
        enough_milk = resources["milk"] >= menu[coffee_choice]["ingredients"]["milk"]
        enough_coffee = resources["coffee"] >= menu[coffee_choice]["ingredients"]["coffee"]

        if enough_water == False:
            print("Sorry there's not enough water.")
        if enough_milk == False:
            print("Sorry there's not enough milk.")
        if enough_coffee == False:
            print("Sorry there's not enough coffee.")


# Helper function to see if the customer has enough money to get their choice of cofee           
def enough_money(quarters, dimes, nickles, pennies, menu, coffee_choice):
    enough_m = True
    total = (quarters * .25) + (dimes * .10) + (nickles * .05) + (pennies * .01)
    if total < menu[coffee_choice]["cost"]:
        enough_m = False
    return enough_m

# Helper function to give change back to customer
def give_change_back(quarters, dimes, nickles, pennies, menu, coffee_choice):
    total = (quarters * .25) + (dimes * .10) + (nickles * .05) + (pennies * .01)
    user_change = total - menu[coffee_choice]["cost"]
    return user_change

def coffee_machine():
    coffee_machine_on = True
    total_money = 0.00
# 1. Prompt user by asking “What would you like? (espresso/latte/cappuccino):”
# a. Check the user’s input to decide what to do next.
# b. The prompt should show every time action has completed, e.g. once the drink is
# dispensed. The prompt should show again to serve the next customer.
    while coffee_machine_on:

        user_coffee_choice = input("What would you like? (espresso/latte/cappuccino): ").lower()

        # 2. Turn off the Coffee Machine by entering “off” to the prompt.
         # a. For maintainers of the coffee machine, they can use “off” as the secret word to turn off
        # the machine. Your code should end execution when this happens.
        if user_coffee_choice == "off":
            coffee_machine_on = False
        elif user_coffee_choice == "espresso" or user_coffee_choice == "latte" or user_coffee_choice == "cappuccino":
            # 4. Check resources sufficient?
            # a. When the user chooses a drink, the program should check if there are enough
            # resources to make that drink.
            # b. E.g. if Latte requires 200ml water but there is only 100ml left in the machine. It should
            # not continue to make the drink but print: “Sorry there is not enough water.”
            # c. The same should happen if another resource is depleted, e.g. milk or coffee.
            if enough_resource(resources, MENU, user_coffee_choice):
                # 5. Process coins.
                # a. If there are sufficient resources to make the drink selected, then the program should
                # prompt the user to insert coins.
                # b. Remember that quarters = $0.25, dimes = $0.10, nickles = $0.05, pennies = $0.01
                # c. Calculate the monetary value of the coins inserted. E.g. 1 quarter, 2 dimes, 1 nickel, 2
                # pennies = 0.25 + 0.1 x 2 + 0.05 + 0.01 x 2 = $0.52
                print("Please insert coins.")
                user_quarters = int(input("How many quarters?: "))
                user_dimes = int(input("How many dimes?: "))
                user_nickles = int(input("How many nickles?: "))
                user_pennies = int(input("How many pennies?: "))
                
                # 6. Check transaction successful?
                # a. Check that the user has inserted enough money to purchase the drink they selected.
                # E.g Latte cost $2.50, but they only inserted $0.52 then after counting the coins the
                # program should say “Sorry that's not enough money. Money refunded.”.
                # b. But if the user has inserted enough money, then the cost of the drink gets added to the
                # machine as the profit and this will be reflected the next time “report” is triggered. E.g.
                # Water: 100ml
                # Milk: 50ml
                # Coffee: 76g
                # Money: $2.5
                # c. If the user has inserted too much money, the machine should offer change.
                # E.g. “Here is $2.45 dollars in change.” The change should be rounded to 2 decimal
                # places.
                if enough_money(user_quarters, user_dimes, user_nickles, user_pennies, MENU, user_coffee_choice):
                    if ((user_quarters * .25) + (user_dimes * .10) + (user_nickles * .05) + (user_pennies * .01)) > MENU[user_coffee_choice]["cost"]:
                        change_back = give_change_back(user_quarters, user_dimes, user_nickles, user_pennies, MENU, user_coffee_choice)
                        print(f"Here is {change_back:.2f} in change.") 
                    # 7. Make Coffee.
                    # a. If the transaction is successful and there are enough resources to make the drink the
                    # user selected, then the ingredients to make the drink should be deducted from the
                    # coffee machine resources.
                    # E.g. report before purchasing latte:
                    # Water: 300ml
                    # Milk: 200ml
                    # Coffee: 100g
                    # Money: $0
                    # Report after purchasing latte:
                    # Water: 100ml
                    # Milk: 50ml
                    # Coffee: 76g
                    # Money: $2.5
                    # b. Once all resources have been deducted, tell the user “Here is your latte. Enjoy!”. If
                    # latte was their choice of drink.
                    total_money += MENU[user_coffee_choice]["cost"]
                    if user_coffee_choice == "espresso":
                        resources["water"] -= MENU[user_coffee_choice]["ingredients"]["water"]
                        resources["coffee"] -= MENU[user_coffee_choice]["ingredients"]["coffee"]
                    else:
                        resources["water"] -= MENU[user_coffee_choice]["ingredients"]["water"]
                        resources["milk"] -= MENU[user_coffee_choice]["ingredients"]["milk"]
                        resources["coffee"] -= MENU[user_coffee_choice]["ingredients"]["coffee"]
                    print(f"Print here is your {user_coffee_choice}. Enjoy!")
                else:
                    user_total_money = (user_quarters * .25) + (user_dimes * .10) + (user_nickles * .05) + (user_pennies * .01)
                    print(f"Sorry ${user_total_money:.2f} not enough money for a {user_coffee_choice} which is ${MENU[user_coffee_choice]["cost"]}. Money refunded.")
            else:
                what_is_depleted(resources, MENU, user_coffee_choice)
                break
        # 3. Print report.
        # a. When the user enters “report” to the prompt, a report should be generated that shows
        # the current resource values. e.g.
        # Water: 100ml
        # Milk: 50ml
        # Coffee: 76g
        # Money: $2.5
        elif user_coffee_choice == "report":
            for resource in resources:
                if resource == "coffee":
                    print(f"{resource}: {resources[resource]}g")
                else:
                    print(f"{resource}: {resources[resource]}ml")
            print(f"Money: ${total_money}")
        else:
            print("You didn't enter a valid option. Try again.")    
        

# Activating the coffee machine!
coffee_machine()