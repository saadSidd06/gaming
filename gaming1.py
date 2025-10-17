'''
Gaming Hall of Fame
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

# Split raw_text into usable lists
name = []
franchise = []
for n in range(len(raw_text)):
    text_line = raw_text[n].split(",")
    name.append(text_line[0])
    if n != (len(raw_text) - 1): # If you are not at the last string
        franchise.append(text_line[1][:-1]) # Slice off the /n. / does not count as a character
    else:
        franchise.append(text_line[1])

print("<< WELCOME TO THE GAMING HALL OF FAME >>")

# Define a function that displays the index + 1, name, and franchise of each character from the list
def listcharacters():
    for n in range(len(name)):
        print(f"{n + 1}. {name[n]} - {franchise[n]}")

listcharacters()

selection_index = input(f"Please enter a number between 1 and {len(name)}: ")
selection = print(f"The chosen figure is {name[int(selection_index) - 1]}")