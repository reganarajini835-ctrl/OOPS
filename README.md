# 🎮 Rock–Paper–Scissors Game using Python (OOP)

## 📌 Project Overview
Rock–Paper–Scissors is a beginner-level Python project developed using Object-Oriented Programming (OOP).

In this game, a human player competes against the computer. The player selects Rock, Paper, or Scissors, while the computer randomly generates its choice. The program compares both choices and announces the winner.

## 🎯 Project Objectives
- Understand Python Classes and Objects.
- Learn Inheritance and Encapsulation.
- Implement methods and constructors.
- Generate random computer choices.
- Apply game logic using conditional statements.
- Improve Python programming skills.

## 🛠️ Technologies Used
- **Programming Language:** Python
- **Concept:** Object-Oriented Programming (OOP)
- **Module:** Random

## 📂 Project Structure

```text
Rock-Paper-Scissors/
│
├── main.py
└── README.md
```

## 🎮 Game Rules

| Player Choice | Beats |
|---|---|
| Rock 🪨 | Scissors ✂️ |
| Paper 📄 | Rock 🪨 |
| Scissors ✂️ | Paper 📄 |

If both players select the same choice, the result is a Draw.

## 🧩 OOP Concepts Implemented

### 1. Player Class
- Acts as the base class.
- Stores player name and choice.
- Contains the `make_choice()` method.

### 2. HumanPlayer Class
- Inherits from Player.
- Accepts input from the user.
- Validates the player's choice.

### 3. ComputerPlayer Class
- Inherits from Player.
- Generates random choices using Python's random module.

### 4. Game Class
- Manages the entire game.
- Controls both players.
- Determines the winner.
- Manages game rounds.

## ⚙️ Features
- Human vs Computer gameplay.
- Random computer selection.
- Input validation.
- Automatic winner detection.
- Draw detection.
- Multiple rounds (optional).

## ▶️ How to Run the Project

**Step 1:** Install Python on your computer.

**Step 2:** Download or clone this project.

**Step 3:** Open the project folder in VS Code or any Python IDE.

**Step 4:** Run the following command:

```bash
python main.py
```

## 💻 Sample Output

```text
Welcome to Rock Paper Scissors!

Enter your name: Alice

Enter your choice (Rock, Paper, Scissors): Rock

Alice chooses Rock
Computer chooses Scissors

🎉 Alice wins!

Play again? (yes/no): no

Thanks for playing!
```

## 🚀 Future Enhancements
- Score tracking system.
- Best of three game mode.
- Multiple player support.
- Graphical User Interface (GUI).
- Player statistics.

## 📚 Learning Outcomes

After completing this project, students will understand:

- How to create classes and objects in Python.
- How inheritance works.
- How to use constructors and methods.
- How to implement encapsulation.
- How to organize code using OOP principles.
- How to develop a simple interactive game.

## 👨‍💻 Project Information

**Project Name:** Rock–Paper–Scissors Game

**Language:** Python

**Difficulty:** Beginner

**Project Type:** Mini Project

**Concept:** Object-Oriented Programming (OOP)

---

⭐ **Thank you for checking out this project!**
