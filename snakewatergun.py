import random 
print("--- Snake - Water - Gun ---")

try:
    n = int(input("Enter number of rounds: "))
except ValueError:
    print("Invalid input for the number of rounds. Please enter an integer.")
    exit()


objects = ['s', 'w', 'g'] 
rounds = 1
comp_win = 0
player_win = 0

while rounds <= n:
    print(f"\n--- Round: {rounds} of {n} ---")
    print("Snake-'s' | Water - 'w' | Gun - 'g'")
    
   
    while True:
        try:
            player = input("Choose your option: ").lower()
            if player in objects:
                break 
            else:
                print("Invalid choice. Please enter 's', 'w', or 'g'.")
        except EOFError:
            print("End of file reached. Exiting game.")
            exit()
    

    computer = random.choice(objects)
    print(f"Computer chose: {computer}")

    
    
    if computer == player:
        print("Draw!!")
        
    
    elif (player == 's' and computer == 'w') or \
         (player == 'w' and computer == 'g') or \
         (player == 'g' and computer == 's'):
        
        player_win += 1  
        print(f"You won Round {rounds}!")

    else:
        comp_win += 1  
        print(f"Computer won Round {rounds}!")
        
    print(f"Current Score -> You: {player_win}, Computer: {comp_win}")
    
    rounds += 1 

print("\n--- Match Results ---")
print(f"Final Score - You: {player_win}, Computer: {comp_win}")

if player_win > comp_win:
    print("You won the match! ")
elif comp_win > player_win: 
    print(" Computer won the match! ") 
else:
    print("Match Draw!! ")