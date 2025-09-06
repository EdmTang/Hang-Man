print("enter a word: ")
word = input()
outword = "-" * len(word)
guessed = False
guessed_letters = []
while ("-" in outword):
    print("guess a character")
    guess = input()
    while guess in guessed_letters:
        print("you've already guessed the character before")
        guess = input("guess a character again\n")
    for i in range(len(word)):
        if (word[i] == guess and guess not in guessed_letters):
            outword = list(outword)
            outword[i] = word[i]
            outword = "".join(outword)
            guessed = True
    if not guessed:
        print("you have not guessed a letter correctly")
    else:
        print(f"you guessed a letter correctly: {outword}")
    guessed_letters.append(guess)
    guessed = False
print(f"Congrgulations you have guessed {word} correctly!1!!!!!")
