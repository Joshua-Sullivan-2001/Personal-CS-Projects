# 0001 Hangman: My Reference Notes

**Project:** 1 (Games) | **Difficulty:** 1 | **Time:** about 3 hours | **Skills:** strings and loops | **Language:** Python 3
**Card:** Guess a hidden word one letter at a time before I run out of lives.
**Repo folder:** `Personal-CS-Projects/projects/0001-hangman`

**My approach:** Get something simple working before making it fancy. Write the Python myself from the pseudocode. Commit after each stage.

---

## 1. Time Plan

| Stage | Task | Time |
| --- | --- | --- |
| 0 | Set up folder and Git | 10 min |
| 1 | Rules in plain English | 15 min |
| 2 | What the game remembers | 10 min |
| 3 | Show the hidden word | 25 min |
| 4 | One turn | 25 min |
| 5 | Loop the turn | 20 min |
| 6 | Win and lose checks | 20 min |
| 7 | Playtest and log bugs | 30 min |
| 8 | Fix bugs and tidy up | 15 min |
| 9 | Push and add link to card | 10 min |

---

## 2. Concepts to Remember

### Strings

* Text I can slice, search and change
* `len()` gives the length
* `word[0]` gives one character (counting starts at 0)
* `in` checks whether one string is inside another
* `.lower()` and `.upper()` change case
* `.isalpha()` checks it is only letters
* `" ".join(...)` glues a list of strings together
* Strings **cannot be changed in place**. Methods return a *new* string

### Loops

* `for` runs once per item in a sequence
* `while` runs while a condition is true
* `break` stops the loop
* `continue` skips to the next go
* A `while` loop that never changes its condition runs forever. `Ctrl + C` stops it

### Warm up first

1. Print each letter of a word on its own line
2. Count down from 5 to 1 with a `while` loop

---

## 3. Set Up (Stage 0)

1. Open the `Personal-CS-Projects` repo
2. Make `projects/0001-hangman` if it is missing
3. Create an empty `hangman.py`
4. Open that folder in a terminal
5. Run `python --version` and `git status`
6. First commit: `git add .` then `git commit -m "Start 0001 hangman"`

---

## 4. Rules (Stage 1)

Write the answers as a comment at the top of `hangman.py`:

1. How is the secret word chosen?
2. What does the player see at the start?
3. What happens each turn?
4. What happens on a right guess?
5. What happens on a wrong guess?
6. How many lives at the start?
7. How do I win?
8. How do I lose?
9. Does a repeated letter cost a life?
10. What happens with input that is not a single letter?

Test: could a friend play on paper from these rules?

---

## 5. What the Game Remembers (Stage 2)

| Needs remembering | Likely type |
| --- | --- |
| Secret word | string |
| Letters tried | list or string |
| Lives left | whole number |
| Words to pick from | list of strings |

No board or turn order because there is one player.

---

## 6. Pseudocode

### Stage 3: show the hidden word

```text
set secret to a fixed word for now
set guessed to a list of a few letters (for testing)
set display to an empty string

for each letter in secret:
    if letter is in guessed:
        add the letter and a space to display
    otherwise:
        add an underscore and a space to display

print display
```

### Stage 4: one turn

```text
ask the player for a letter
make it lowercase
add it to guessed

if the guess is in the secret word:
    say good guess
otherwise:
    take one life away
    say wrong and show lives left
```

### Stage 5: the loop

```text
while lives is above 0:
    build and show the hidden word
    show lives left and letters tried
    do one turn
```

### Stage 6: win and lose

```text
inside the loop after building the display:
    if there are no underscores left:
        print win message
        stop the loop

after the loop:
    if lives is 0:
        print lose message and reveal the word
```

Why is the win check before the next guess? Why is the lose check after the loop?

### Input checks

```text
after asking for a guess:
    if the guess is not exactly one character
    or is not a letter:
        tell the player what to type
        skip the rest of this turn

    if the guess was already tried:
        tell the player
        skip the rest of this turn
```

### Random word

```text
make a list of at least 6 words
pick one at random
use it as the secret word
```

Look up the `random` module for the function.

---

## 7. Playtest Checklist

1. Win by guessing every letter
2. Lose by running out of lives
3. Capital letter such as `P` still works
4. Empty input rejected
5. Two letters such as `ab` rejected
6. Number such as `5` rejected
7. Symbol such as `!` rejected
8. Same letter twice costs no life
9. A letter that appears twice reveals both
10. Final missing letter triggers the win straight away
11. Losing on the last life shows the word
12. Lives never go below 0
13. Different words appear across several runs

### Bug log template

```text
Bug:
How to repeat it:
What I expected:
What happened:
Fix:
Fixed? yes / no
```

### Common errors

| Error | Usually means |
| --- | --- |
| `IndentationError` | Inconsistent spaces. Use 4 everywhere |
| `SyntaxError` | Missing colon, bracket or quote. Check the line above too |
| `NameError` | Misspelt variable or used before it exists |
| Infinite loop | Lives never change. `Ctrl + C` |
| `TypeError` | Mixing a number and a string |

---

## 8. Stretch Goals (only when everything works)

1. Play again
2. Hangman drawing that grows as lives drop
3. Words read from a `.txt` file
4. Difficulty levels (change the lives)
5. Guessed letters in alphabetical order
6. Move the display code into a function
7. Hints that cost a life
8. Win and loss score across rounds

---

## 9. Git and GitHub

1. Commit after each working stage
2. Push with `git push` (`git push -u origin main` the first time)
3. Check `hangman.py` and `README.md` are in `projects/0001-hangman` on GitHub
4. README stays as it is
5. Card link: `https://github.com/Joshua-Sullivan-2001/Personal-CS-Projects/tree/main/projects/0001-hangman`
6. Tick the card when the self-check passes

Commit message ideas:

* "Add secret word and display"
* "Add single turn input"
* "Add game loop"
* "Add win and lose checks"
* "Add input validation"
* "Fix repeat guess bug"

---

## 10. Final Self-Check

1. Runs start to finish without errors
2. A win and a loss both work
3. Bad input never crashes it
4. I can explain each loop in my own words
5. All the code is mine and I understand it
6. Everything is committed and pushed
7. Link is on the card and the card is ticked

---

## 11. References

* [Python string methods](https://docs.python.org/3/library/stdtypes.html#string-methods)
* [The Python tutorial](https://docs.python.org/3/tutorial/)
* [The random module](https://docs.python.org/3/library/random.html)
