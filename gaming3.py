'''
Gaming Hall of Fame - Quiz
Allows user to quiz themselves on a video game character, and score themselves
Author: Saad Siddiqui
When: October 1, 2025
'''
points = 0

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

# Define a function that gives hints
def hint(attempts, chosen_franchise):
    if attempts == 2:
        print(f"Hint 1: The chosen franchise has {len(chosen_franchise.split())} word(s).")
    
    if attempts == 3:
        chosen_franchise = chosen_franchise.title()  # Capitalize words
        secret_franchise = ""

        for i in range(len(chosen_franchise)):
            if chosen_franchise[i] == " ":
                secret_franchise += " "
            elif i == 0 or chosen_franchise[i-1] == " ":
                secret_franchise += chosen_franchise[i]   # keep first letter of each word
            else:
                secret_franchise += "*"

        print(f"Hint 2: The franchise is {secret_franchise}")

def award_points(attempts):
    if attempts == 1:
        return 3
    elif attempts == 2:
        return 2
    elif attempts == 3:
        return 1
    else:
        return 0

# Define a function to run each quizzing
def quiz(points):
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
            earned = award_points(attempts)
            print(f"Points earned: {earned}")
            points += earned
        else:
            print("Incorrect guess")
            attempts = attempts + 1
            hint(attempts, franchise[selection_index])
            earned = award_points(attempts)
    if not done:
        print(f"Out of guesses! The correct answer was {franchise[selection_index]}")
        print("Points earned: 0")
        done = True

    return points

# Run quiz
points = quiz(points)
while True:
    again = input("Play again (y/n)? ")
    if again == "n" or again == "N":
        break
    elif again == "y" or again == "Y":
        points = quiz(points)

print("")
print(f"Total points: {points}")

if points >= 16:
    print("Golden keyboard! Pro level!")
elif 11 <= points <= 15:
    print("Close call, almost a win.")
elif 6 <= points <= 10:
    print("Checkpoint! Time to save.")
else:
    print("Press F for better luck.")

print("Thanks for playing!")
    


