#!/usr/bin/env python3
"""
Simple text adventure demonstrating `if`/`else` statements.
Run: python game.py
"""
import sys


def prompt_choice(prompt, choices):
    choice = input(prompt).strip().lower()
    if choice in choices:
        return choice
    # basic validation using if/else
    if choice == "":
        print("You need to type something.")
    else:
        print("I didn't understand that.")
    return None


def adventure():
    print("Welcome to the Treasure Cave!")
    name = input("What's your name, adventurer? ").strip()
    if not name:
        name = "Friend"
    print(f"Hello, {name}. You stand at the cave entrance.")

    while True:
        print("You see two paths: one to the LEFT (dark) and one to the RIGHT (lit).")
        choice = None
        while choice is None:
            choice = prompt_choice("Which way do you go? (left/right) ", {"left", "right"})

        if choice == "left":
            print("The darkness swallows you for a moment, then your torch reveals a sleeping dragon.")
            sub = None
            while sub is None:
                sub = prompt_choice("Do you SNEAK past it or ATTACK? (sneak/attack) ", {"sneak", "attack"})

            if sub == "sneak":
                print("You hold your breath and creep by. You find a small chest of coins. You win!\n")
            else:
                print("The dragon wakes and breathes fire. You barely escape with singed eyebrows.\n")

        else:  # right
            print("The lit path leads to an old rickety bridge over a deep chasm.")
            sub = None
            while sub is None:
                sub = prompt_choice("Do you CROSS the bridge or GO BACK? (cross/back) ", {"cross", "back"})

            if sub == "cross":
                print("Halfway across the bridge snaps! You jump and grab the ledge. A kindly sprite pulls you up and gives you a gem. You win!\n")
            else:
                print("You go back to the cave entrance and reconsider your choices.\n")

        again = None
        while again is None:
            again = prompt_choice("Play again? (yes/no) ", {"yes", "no", "y", "n"})

        if again in ("no", "n"):
            print(f"Farewell, {name}. Thanks for playing!")
            break


def main():
    try:
        adventure()
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye!")
        sys.exit(0)


if __name__ == "__main__":
    main()
