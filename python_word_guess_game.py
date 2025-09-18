
#                        Python Word Guess

name = input("Enter name: ")
print("Welcome " + name + " time to play!")

secret_word = "python"

lives = 10

guess_string = ""

while lives > 0:

	character_left = 0

	for character in secret_word:

		if character in guess_string:
			print(character)
		else:
			print("-")
			character_left += 1

	if character_left == 0:
		print("You Won!")
		break


	guess = input("Enter a letter: ")
	guess_string += guess

	if guess not in secret_word:
		lives -= 1
		print("Try one more")
		print(f"You have {lives} lives left")

		if lives == 0:
			print("Game Over")