import os
import time
import random
import sys
import termios
import tty

# Just removes the text at the top of the terminal.
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

clear_screen()
clear_screen()

# Discards any pending keyboard input on macOS/Linux terminals.
def clearKeyboard():
    if sys.stdin.isatty():
        termios.tcflush(sys.stdin.fileno(), termios.TCIFLUSH)


# Displays text one character at a time.
# ORIGINAL FUNCTION — kept unchanged.
def slowTyping(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)


# Protected version for animations.
# Typed characters are not echoed and pending input is discarded.
def slowTypingBlocked(text, delay=0.03):
    if not sys.stdin.isatty():
        slowTyping(text, delay)
        return

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)

    try:
        # Switch to character-by-character terminal input.
        tty.setcbreak(fd)

        # Turn off the display of typed characters.
        new_settings = termios.tcgetattr(fd)
        new_settings[3] &= ~termios.ECHO
        termios.tcsetattr(fd, termios.TCSANOW, new_settings)

        # Discard anything typed before the animation starts.
        termios.tcflush(fd, termios.TCIFLUSH)

        # Run your original typewriter function.
        slowTyping(text, delay)

    finally:
        # Discard keys pressed during the animation.
        termios.tcflush(fd, termios.TCIFLUSH)

        # Restore the terminal exactly as it was.
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)


# ==========================================
#             COIN FLIP: JACKPOT
# ==========================================


# ==========================================
#     How the coin looks on both sides
# ==========================================

def show_coin(side):
    if side == "HEADS":
        print("       .-----------.")
        print("      /  _________  \\")
        print("     |  /         \\  |")
        print("     | |   HEADS   | |")
        print("     |  \\_________/  |")
        print("      \\             /")
        print("       '-----------'")
    else:
        print("       .-----------.")
        print("      /  _________  \\")
        print("     |  /         \\  |")
        print("     | |   TAILS   | |")
        print("     |  \\_________/  |")
        print("      \\             /")
        print("       '-----------'")


# ==========================================
#          MAIN MENU - TITLE SCREEN
# ==========================================

clearKeyboard()
clear_screen()

slowTypingBlocked("-------------------------------------\n", 0.02)
slowTypingBlocked("       Coin Flip: Jackpot\n", 0.04)
slowTypingBlocked("-------------------------------------\n", 0.02)
slowTypingBlocked("           .-------.\n")
slowTypingBlocked("          /         \\\n")
slowTypingBlocked("         |  HEADS    |\n")
slowTypingBlocked("         |  or TAILS |\n")
slowTypingBlocked("          \\         /\n")
slowTypingBlocked("           '-------'\n\n")

clearKeyboard()
choice = input(
    "\nType Start to begin the game or Credits to see them \n\n> "
).strip().title()

clear_screen()


# ==========================================
#                PLAY GAME
# ==========================================

if choice == 'Start':

    clear_screen()

    slowTypingBlocked("Beginning the game...", 0.05)
    time.sleep(1)
    clear_screen()

    # Player statistics
    coins = 1000
    total_flips = 0
    heads_count = 0
    tails_count = 0

    # Upgrade variables
    multiplier = 1.5
    multiplier_level = 0
    multiplier_cost = 5

    jackpot_level = 0
    jackpot_cost = 15

    # Prestige variables
    prestige_points = 0
    prestige_requirement = 1000

    # Main game loop
    running = True

    while running:
        clear_screen()

        # Calculate the permanent prestige bonus.
        prestige_bonus = 1 + (prestige_points * 0.10)

        print("-------------------------------------")
        print("        COIN FLIP: JACKPOT")
        print("-------------------------------------")
        print("              .-------.")
        print("             /         \\")
        print("            |   COIN    |")
        print("             \\         /")
        print("              '-------'")
        print()

        # Display the player's stats.
        print(f"Coins: {coins}")
        print(f"Total Flips: {total_flips}")
        print(f"Heads: {heads_count}")
        print(f"Tails: {tails_count}\n")
        print(f"Multiplier: x{multiplier:.1f}")
        print(f"Jackpot Level: {jackpot_level}\n")
        print(f"Prestige Points: {prestige_points}")
        print(f"Prestige Bonus: x{prestige_bonus:.2f}")
        print(f"\nYou Can Prestige At: {prestige_requirement} coins\n")

        # Show the result percentages after the first flip.
        if total_flips > 0:
            print(
                f"Heads Rate: "
                f"{heads_count / total_flips * 100:.1f}%"
            )
            print(
                f"Tails Rate: "
                f"{tails_count / total_flips * 100:.1f}%"
            )

        print("\n-------------------------------------")
        print("            THE SHOP")
        print("-------------------------------------")
        print("1. Flip the Coin\n")
        print(
            f"2. Multiplier Upgrade - Level {multiplier_level}"
            f" - Cost: {multiplier_cost} coins\n"
        )
        print(
            f"3. Jackpot Upgrade - Level {jackpot_level}"
            f" - Cost: {jackpot_cost} coins\n"
        )
        print("4. View Stats\n")
        print("5. Prestige - Rebirth\n")
        print("6. Reset Game\n")
        print("7. Quit")

        command = input("\nChoose an option\n> ").strip().lower()

        # ----------------------------------
        #      OPTION 1: FLIP THE COIN
        # ----------------------------------
        if command == "1":

            clear_screen()
            clearKeyboard()

            # Keyboard input is ignored during the animation.
            slowTypingBlocked("Flipping the coin now", 0.10)
            slowTypingBlocked("...\n\n", 0.25)

            # Choose heads or tails randomly.
            result = random.choice(["HEADS", "TAILS"])

            # Update flip statistics.
            total_flips += 1

            if result == "HEADS":
                heads_count += 1
            else:
                tails_count += 1

            # Calculate the reward.
            reward = max(1, int(multiplier * prestige_bonus))

            # Jackpot upgrades improve the chance of bonus coins.
            jackpot_chance = min(10 + jackpot_level * 5, 50)

            clear_screen()
            print("------------------------------------")
            print(f"        IT LANDED ON {result}!")
            print("------------------------------------")

            show_coin(result)

            coins += reward
            print(f"\nYou earned {reward} coins!")

            # Check whether the player got a jackpot bonus.
            if random.randint(1, 100) <= jackpot_chance:
                bonus = reward * 3
                coins += bonus
                print(f"JACKPOT! Bonus +{bonus} coins!")

            input("\nPress Enter to continue...")
            clear_screen()

        # ----------------------------------
        #    OPTION 2: MULTIPLIER UPGRADE
        # ----------------------------------
        elif command == "2":

            if coins >= multiplier_cost:
                coins -= multiplier_cost
                multiplier_level += 1
                multiplier += 1.5

                # Each new upgrade costs more.
                multiplier_cost = int(multiplier_cost * 2)

                print("\nMultiplier upgraded!")
                print(f"New multiplier: x{multiplier:.1f}")
            else:
                print("\nNot enough coins!")

            time.sleep(1.2)

        # ----------------------------------
        #      OPTION 3: JACKPOT UPGRADE
        # ----------------------------------
        elif command == "3":

            if coins >= jackpot_cost:
                coins -= jackpot_cost
                jackpot_level += 1

                jackpot_cost = int(jackpot_cost * 2.5)

                print("\nJackpot upgraded!\n")
                print("Your chance of a bonus is now higher!")
            else:
                print("\nNot enough coins!")

            time.sleep(1.45)

        # ----------------------------------
        #       OPTION 4: VIEW STATISTICS
        # ----------------------------------
        elif command == "4":

            clear_screen()
            print("========== STATISTICS ==========")
            print(f"Total flips: {total_flips}\n")
            print(f"Heads: {heads_count}")
            print(f"Tails: {tails_count}\n")
            print(f"Current Coins: {coins}\n")

            if total_flips > 0:
                print(
                    f"Heads: "
                    f"{heads_count / total_flips * 100:.1f}%"
                )
                print(
                    f"Tails: "
                    f"{tails_count / total_flips * 100:.1f}%"
                )
            else:
                print("You must flip the coin to begin!")

            print("================================")
            input("\nPress Enter to return to the shop...")
            clear_screen()

        # ----------------------------------
        #            OPTION 5: PRESTIGE
        # ----------------------------------
        elif command == "5":

            if coins >= prestige_requirement:

                # Prestige increases permanent bonus points.
                prestige_points += 1.5

                # Reset coins and upgrades.
                coins = 0
                multiplier = 1.5
                multiplier_level = 0
                multiplier_cost = 10

                jackpot_level = 0
                jackpot_cost = 25

                # Make the next prestige more difficult.
                prestige_requirement *= 1.5

                print("\nPRESTIGE SUCCESSFUL!\n")
                print(f"Prestige points: {prestige_points}\n")
                print("Your permanent bonus has increased!")
                time.sleep(3.2)

            else:
                print(
                    f"\nYou need {prestige_requirement} coins "
                    f"to prestige!"
                )

            time.sleep(1.45)

        # ----------------------------------
        #         OPTION 6: RESET THE GAME
        # ----------------------------------
        elif command == "6":

            confirm = input(
                "\nReset all progress? Type yes to confirm: "
            ).strip().lower()

            if confirm == "yes":
                clear_screen()

                coins = 0
                total_flips = 0
                heads_count = 0
                tails_count = 0

                multiplier = 1.5
                multiplier_level = 0
                multiplier_cost = 5

                jackpot_level = 0
                jackpot_cost = 15

                prestige_points = 0
                prestige_requirement = 1000

                print("\nGame reset successfully!")
                time.sleep(1.42)
            else:
                print("\nReset cancelled.")
                time.sleep(1.25)
                clear_screen()

        # ----------------------------------
        #              OPTION 7: QUIT
        # ----------------------------------
        elif command == "7":

            clear_screen()

            slowTypingBlocked("The coin stops spinning...\n\n", 0.04)
            slowTypingBlocked("\nThanks for playing Jackpot!\n", 0.04)

            time.sleep(1.60)
            clear_screen()

            slowTypingBlocked("\nIf you wish to play again\n\n", 0.04)
            slowTypingBlocked(
                "\nPress the up arrow and the return/enter button's "
                "one after another\n\n\n",
                0.04
            )

            # Stop the main game from running.
            running = False

        # ----------------------------------
        #             INVALID INPUT
        # ----------------------------------
        else:
            print("\nInvalid option!\nYou need to Choose from 1-7.")
            time.sleep(2)


# ----------------------------------
#               CREDITS
# ----------------------------------
elif choice == 'Credits':

    clearKeyboard()
    clear_screen()

    slowTypingBlocked("-----------\n", delay=0.05)
    slowTypingBlocked("  Credits", delay=0.1)
    slowTypingBlocked("\n-----------\n", delay=0.05)
    slowTypingBlocked("\nDeveloper - Eduardo R.\n", delay=0.05)
    slowTypingBlocked("\nPast names - LUCKY STREAK\n\n", delay=0.05)

    time.sleep(3.5)
    clear_screen()