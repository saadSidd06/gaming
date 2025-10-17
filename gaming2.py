'''
Gaming Hall of Fame - Quiz
Allows user to choose a video game character from a .txt file
Author: Saad Siddiqui
When: October 1, 2025
'''
# Choose a .txt file and extract data
chosen_file = input("Enter a filename: ")
filemode = 'r'
raw_text = []
file = open(chosen_file, 'r')
for line in file:
    raw_text.append(line)
file.close()

# Split raw_text into usable lists
name = []
franchise = []
for n in range(len(raw_text)):
    if raw_text[n].strip(): # skip empty lines
        text_line = raw_text[n].split(",")
        name.append(text_line[0])
        franchise.append(text_line[1].replace('\n', '')) # Slice off the /n. / does not count as a character

print("<< WELCOME TO THE GAMING HALL OF FAME >>")

# Define a function that displays the index + 1, name, and franchise of each character from the list
def listcharacters():
    for n in range(len(name)):
        print(f"{n + 1}. {name[n]} - {franchise[n]}")

listcharacters()

# Define a function to run each quizzing
def quiz():
    print("")
    selection_index = input(f"Please enter a number between 1 and {len(name)}: ")
    selection_index = int(selection_index) - 1
    selection = print(f"The chosen figure is {name[selection_index]}")
    done = False
    attempts = 1
    while not done and attempts <= 3:
        print(f"ATTEMPT {attempts}")
        guess = input("Guess the franchise: ")
        if guess == franchise[selection_index]:
            print("Correct! Well done, Player")
            done = True
        else:
            print("Incorrect guess")
            attempts = attempts + 1

    if not done:
        print(f"Out of guesses! The correct answer was {franchise[selection_index]}")
        done = True

# Run quiz
quiz()
while True:
    again = input("Play again (y/n)? ")
    if again == "n" or again == "N":
        break
    elif again == "y" or again == "Y":
        quiz()

print("Thanks for playing!")