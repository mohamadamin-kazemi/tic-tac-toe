# 🎮 Tic-Tac-Toe (Python CLI)

A clean, object-oriented command-line implementation of the classic **Tic-Tac-Toe** game built with Python.  
This project demonstrates structured programming, basic game logic design, and interactive CLI development.

Repository: [mohamadamin-kazemi/tic-tac-toe](https://github.com/mohamadamin-kazemi/tic-tac-toe)

---

## 📌 Features

- 🧠 Fully functional Tic-Tac-Toe game logic
- 👤 Two-player mode (X and O)
- 🎲 Randomized starting player
- ✅ Input validation and error handling
- 🏆 Win detection (rows, columns, diagonals)
- 🤝 Tie detection
- 🖥️ Simple and clean command-line interface
- 🧱 Object-oriented design using Python classes

---

## 📁 Project Structure

```text
TIC-TAC-TOE/
├── .vscode/
├── src/
│   └── main.py
├── .gitignore
├── LICENSE
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone [https://github.com/mohamadamin-kazemi/tic-tac-toe.git](https://github.com/mohamadamin-kazemi/tic-tac-toe.git)
cd tic-tac-toe
```

### 2. Run the game

Make sure you have **Python 3.8+** installed.

```bash
python src/main.py
```

---

## 🎮 How to Play

The board positions are numbered **1 to 9**:

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

- Players take turns entering a number (1–9) to place their mark.
- First player is chosen randomly.
- The game ends when:
  - A player wins, or
  - The board is full (tie)

---

## 🧠 Game Logic Overview

- The board is represented as a list of 9 elements.
- Winning combinations are predefined (rows, columns, diagonals).
- Each move is validated before being applied.
- After every move, the game checks:
  - Win condition
  - Draw condition

---

## 🛠️ Requirements

- Python 3.8 or higher
- No external dependencies required

---

## 📄 License

This project is licensed under the terms of the **MIT License**. See the `LICENSE` file for details.

---

## 👨‍💻 Author

Developed by **mohamadamin-kazemi**

---

## ⭐ Feedback

If you like this project, feel free to ⭐ the repository and suggest improvements!
