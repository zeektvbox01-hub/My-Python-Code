"""Want to roll a dice? Well,you can with this program!"""

import random

def roll_dice_main():
    """Main function for rolling dice"""
    dice_sides = roll_dice_prepare("sides")
    dice_amount = roll_dice_prepare("dice")
    roll_dice_roller(dice_sides, dice_amount)


def roll_dice_prepare(asking_for: str) -> int:
    """Asks the user for a choice"""
    while True:
        try:
            requested = int(input(f"How many {asking_for} do you want? "))
            if requested < 1:
                raise ValueError
            return requested
        except ValueError:
            print("Please input a positive integer.")


def roll_dice_roller(dice_sides: int, dice_amount: int):
    """Rolls the dice"""
    while True:
        current_dice_amount = dice_amount
        rolls = []
        print("Rolling dice...")
        while current_dice_amount > 0:
            rolls.append(random.randint(1, dice_sides))
            current_dice_amount -= 1
        print(f"You rolled... {rolls}")
        if not roll_dice_continue():
            break

def roll_dice_continue() -> bool:
    """Ask the user to continue"""
    while True:
        continue_rolling = str(input("Do you want to continue?(Yes/No) ")).strip().lower()
        if continue_rolling not in ["yes","no"]:
            print("Please pick Yes or No.")
        else:
            return continue_rolling != "no"

roll_dice_main()
