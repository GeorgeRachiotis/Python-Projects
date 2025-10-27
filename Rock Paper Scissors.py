Play_more = "yes"
while Play_more == "yes":
  import random

  def get_choices():
    player_choice = input("Enter a choice (rock, paper, scissors):").lower()
    options = ["rock", "paper", "scissors"]
    while player_choice not in options:
      player_choice = input("Invalid input. Please enter 'rock', 'paper', or 'scissors'.").lower()
      if player_choice in options:
        break
    computer_choice = random.choice(options)
    choices = {"player": player_choice, "computer": computer_choice}
    return choices

  def check_win(player, computer):
    print(f"You chose {player}, computer chose {computer}")
    if player == computer:
      return "It's a tie!"
    elif player == "rock":
      if computer == "scissors":
        return "Rock smashes scissors! You win!"
      else:
        return "Paper covers rock! You lose."
    elif player == "paper":
      if computer == "scissors":
        return "Scissors cuts paper! You lose."
      else:
        return "Paper covers rock! You win!"
    elif player == "scissors":
      if computer == "paper":
        return "Scissors cuts paper! You win!"
      else:
        return "Rock smashes scissors! You lose."
  
  choices = get_choices()
  result = check_win(choices["player"], choices["computer"])
  print(result)
  
  Play_more = input("Do you want to play again? (yes/no):").lower()
  while Play_more not in ["yes", "y", "no", "n"]:
    Play_more = input("Invalid input. Please enter 'yes' or 'no' (Or Y/N).").lower()
    if Play_more in ["yes", "y", "no", "n"]:
      break
if Play_more == "no" or "n":
  print("Thanks for playing!")