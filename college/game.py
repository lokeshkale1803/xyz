import random

user_score = 0
com_score = 0

l = ["Stone", "paper", "scissor"]

print("--- Welcome to Stone, Paper, Scissor (5 Rounds) ---")

for i in range(5):
    # .capitalize() ensures "stone" or "STONE" works too
    user_choice = input(f"\nRound {i+1}: Enter Your choice: ").capitalize()
    com_choice = random.choice(l) # Corrected: random.choice (not choise)
    
    print(f"Computer chose: {com_choice}")

    # Check for Win
    if (user_choice == "paper" and com_choice == "Stone") or \
       (user_choice == "Stone" and com_choice == "scissor") or \
       (user_choice == "scissor" and com_choice == "paper"):
        print("You win this round!")
        user_score += 1
    
    # Check for Tie
    elif user_choice == com_choice:
        print("It's a tie!")
    
    # Otherwise, Computer wins
    else:
        print("Computer wins this round!")
        com_score += 1

print("\n--- Final Results ---")
print(f"Your Score: {user_score}")
print(f"Computer Score: {com_score}")

if user_score > com_score:
    print("Congratulations! You won the game!")
elif com_score > user_score:
    print("Computer won the game. Better luck next time!")
else:
    print("The game ended in a draw!")