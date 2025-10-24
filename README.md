# 🃏 Basic BlackJack Game

A simple **command-line Blackjack game** built using Python.  
The project follows standard casino Blackjack rules, allowing you to play against the computer.  
It demonstrates Python concepts like loops, conditionals, functions, and randomization while providing an interactive and fun gaming experience in the terminal.

---

## 🎯 Project Description

The **Blackjack Game** is a Python-based command-line application that simulates the classic casino card game in a simple, interactive way. The objective of the game is for the player to get a hand value as close to **21** as possible without exceeding it, while competing against the computer, which acts as the dealer. This project demonstrates the use of Python programming fundamentals, including functions, conditionals, loops, and the `random` module to generate unpredictable card draws, closely replicating the experience of a real blackjack game.

At the start of the game, both the player and the dealer are dealt two cards. The numerical values of the cards are calculated, with face cards (Jack, Queen, King) each counting as 10, and the Ace dynamically valued at either 11 or 1 depending on the player’s hand. The player can choose to draw another card (“hit”) or stop drawing (“stand”). The computer follows a set of rules — it continues drawing cards until its total is at least 17. Once both the player and the dealer complete their turns, the scores are compared to determine the outcome: win, lose, draw, or blackjack.

The game incorporates logic to handle various scenarios, including natural blackjacks, busts (scores over 21), and adaptive Ace handling. It also uses a structured function-based design, making the code modular and easy to understand. Each function performs a clear purpose — dealing cards, calculating scores, comparing results, and running the main game loop. The use of descriptive print statements ensures an engaging command-line experience for the player.

This project not only enhances understanding of **Python programming logic** but also demonstrates **problem-solving, algorithmic thinking, and program flow control**. It serves as a foundational example for beginners exploring how to design simple interactive games and can be further extended into a graphical version using Python libraries such as `tkinter` or `pygame`. Overall, the Blackjack Game provides both entertainment and a solid learning experience in programming and game development.

---

## 🕹️ How to Play

1. Run the game using the command below:
   ```bash
   python3 blackjack.py
2.You’ll start with two cards and see one of the dealer’s cards.

Choose whether to:

Type y → to draw another card

Type n → to pass your turn

Try to get as close to 21 as possible without going over!

Technologies Used

Python 3

Random module for card selection

Terminal I/O for user interaction
