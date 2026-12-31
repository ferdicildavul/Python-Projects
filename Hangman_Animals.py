import random
stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']
logo = r''' 
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/    '''

print(logo)
animal_list = ["fox", "owl" , "crab", "snail", "koala", "wolf", "deer", "badger", "flamingo", "sloth", "peacock", "hedgehog", "canary", "fish", "horse", "panther"]
lives = 6
chosen_animal= random.choice(animal_list)

placeholder= ""
word_lenght = len(chosen_animal)
for position in range(word_lenght):
    placeholder += "_"
print(placeholder)

game_over = False
correct_letters = [] 
while not game_over:
    guess=input("\nGuess a letter: ").lower()

    if guess in correct_letters:
        print(f"You've already guessed {guess}.")

    display = ""

    for letter in chosen_animal:
        if letter == guess:
            correct_letters.append(letter)
            display += letter
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print(display)

    if guess not in chosen_animal:
        lives -= 1
        print(f"Your guess is '{guess}' and it is incorrect.\nYou have {lives} lives left.")
        if lives == 0:
            game_over = True
            print(f"\n********IT WAS {chosen_animal.upper()}********\n********YOU LOSE!!!********")

    if "_" not in display:
        game_over = True
        print(f"\n********IT WAS {chosen_animal.upper()}********\n********YOU WIN!!!********")

    print(stages[lives])

input("\nPress Enter to exit the game.")
