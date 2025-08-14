import random

def hangman():
    words = ['apple', 'table', 'chair', 'house', 'plant']
    word = random.choice(words)
    guessed = ['_'] * len(word)
    guessed_letters = set()
    attempts = 6

    print('Welcome to Hangman!')
    print('Guess the word: ' + ' '.join(guessed))

    while attempts > 0 and '_' in guessed:
        guess = input('Enter a letter: ').lower()
        if not guess.isalpha() or len(guess) != 1:
            print('Please enter a single letter.')
            continue
        if guess in guessed_letters:
            print('You already guessed that letter.')
            continue
        guessed_letters.add(guess)
        if guess in word:
            for i, letter in enumerate(word):
                if letter == guess:
                    guessed[i] = guess
            print('Correct! ' + ' '.join(guessed))
        else:
            attempts -= 1
            print(f'Wrong! Attempts left: {attempts}')
            print(' '.join(guessed))
    if '_' not in guessed:
        print(f'Congratulations! You guessed the word: {word}')
    else:
        print(f'Sorry, you lost. The word was: {word}')

if __name__ == '__main__':
    hangman()
