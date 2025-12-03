with open("story.txt", "r") as file:
    story = file.read()

word = set()
startOfWord = -1
targetStart = "<"
targetEnd = ">"
# Extract words from the story enclosed in < and >

for i, char in enumerate(story):
    if char == targetStart:
        startOfWord = i
    # If the start of the word is found, set startOfWord to current index

    if char == targetEnd and startOfWord != -1:
        Wrd = story[startOfWord: i + 1]
        word.add(Wrd)
        startOfWord = -1
# If the end of the word is not found, reset startOfWord

answers = {}
# Collect user inputs for each word

for Wrd in word:
    answer = input(f"Enter a word for " + Wrd+ ": ").strip()
    answers[Wrd] = answer
# Replace each word in the story with the user's input

for wrd in word:
    story = story.replace(wrd, answers[wrd])
# Print the final story with user inputs

print(story)