#🛑 SNAKE WATER GUN 🛑

# ask the user to make a choice
# if choice is not valid 
# print an error
# let the computer to make a choice
# print choices (emojis)
# determine the winner
# ask the user if they want to continue 
# if not
# terminate 

import random 
print("WELCOME TO THE GAME")
print()
choices = ("s" , "w", "g")

emojis = {
"s" : "🐍",
"w" : "💧",
"g" : "🔫",
}
while True:
	user_choice = input("Snake , water , gun ?? (s/w/g) :  ").lower()
	
	if user_choice not in choices :
		print("Invalid choice")
		continue 
		
	computer_choice = random.choice(choices)
	
	print(f" you choose {emojis[user_choice]}")
	print(f" computer choose {emojis[computer_choice]}")
	
	if user_choice == computer_choice:
		print("Tie!")
		
	elif (
	(user_choice == "s"  and computer_choice == "w") or (user_choice == "w"  and computer_choice == "g") or (user_choice == "g"  and computer_choice == "s")):
		print("You win")
		
	else:
		print("You lose")
		
	should_continue = input("continue? (y/n) :  ").lower()
	
	if should_continue == "n":
		break
	
print()
print("THANK YOU")