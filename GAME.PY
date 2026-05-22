import random

def stone_paper_scissors():
    print("\n--- Stone, Paper, Scissors ---")
    options = ["Stone", "Paper", "Scissors"]
    user_choice = input("Enter Stone, Paper, or Scissors: ").capitalize()
    
    if user_choice not in options:
        print("Invalid choice! Please try again.")
        return

    computer_choice = random.choice(options)
    print(f"Computer chose: {computer_choice}")

    if user_choice == computer_choice:
        print("It's a tie!")
    elif (user_choice == "Stone" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Stone") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        print("You win! ")
    else:
        print("Computer wins! ")

def dice_roll():
    print("\n--- Dice Roll Game ---")
    input("Press Enter to roll the dice...")
    
    user_roll = random.randint(1, 6)
    comp_roll = random.randint(1, 6)
    
    print(f"You rolled: {user_roll}")
    print(f"Computer rolled: {comp_roll}")
    
    if user_roll > comp_roll:
        print("You win! ")
    elif comp_roll > user_roll:
        print("Computer wins! ")
    else:
        print("It's a draw! ")

def main_menu():
    while True:
        print("\n==== MINI GAME MENU ====")
        print("1. Play Stone - Paper - Scissors")
        print("2. Play Dice Roll")
        print("3. Exit")
        
        choice = input("Select an option (1-3): ")
        
        if choice == '1':
            stone_paper_scissors()
        elif choice == '2':
            dice_roll()
        elif choice == '3':
            print("Thanks for playing! Goodbye.")
            break
        else:
            print("Invalid selection. Please choose 1, 2, or 3.")

# Run the program
if __name__ == "__main__":
    main_menu()