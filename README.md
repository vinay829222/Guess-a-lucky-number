# 🎲 Guess The Lucky Number(1-100)

## 📖 Description

The **Lucky Number Guessing Game** is a beginner-friendly web application built with Django, Bootstrap, and JavaScript. The user tries to guess a randomly generated number between 1 and 100 within three attempts. After each guess, the game provides helpful feedback indicating whether the guess was too small, too large, or correct. The game is designed to be simple, interactive, and engaging, making it a perfect project for learning how Django templates, dynamic data, and JavaScript work together.

---

## ✅ Features

✔ Random lucky number between 1 and 100  
✔ Input validation – empty guesses are not allowed  
✔ Limited to 3 attempts per game  
✔ Helpful alerts for feedback after each guess  
✔ Reloads the page upon win or when attempts are exhausted  
✔ Styled using Bootstrap for a responsive design  

---

## 🛠 Technologies Used

- **Python & Django** – Backend logic and template rendering  
- **Bootstrap** – For styling and layout  
- **JavaScript** – Handles user interaction and game logic  
- **HTML** – For the structure of the webpage

---

## 🚀 How to Run Locally

### Prerequisites:
✔ Python installed  
✔ Django installed  
✔ Virtual environment recommended  

### Steps:

1. Clone or download the project from GitHub.

2. Create and activate a virtual environment:

   ```bash
   python -m venv env
   .\env\Scripts\Activate   # For Windows PowerShell
3. Install Django
   ```bash
   pip install django


   
4. Run migrations:
   ```bash
   python manage.py migrate

5. Start the server:
   ```bash
   python manage.py runserver
   
6. Open your browser and go to:
   ```bash
   http://127.0.0.1:8000/

7. Navigate to the Lucky Number Guessing Game page and start playing!



📖 How to Play

1. Enter a number between 1 and 100 in the input box.
2. Click Check Now.
3. Alerts will guide you whether your guess is too small, too large, or correct.
4. You have 3 attempts to guess the right number.
5. After winning or exhausting attempts, the page will reload for a new game.

## ⚙ Notes

✔ The lucky number is dynamically passed from Django’s view into the template  
✔ The game logic is handled entirely in JavaScript  
✔ Input validation ensures empty guesses are not processed  
✔ Page reloads are used to reset the game state  

---
## 📸 Screenshot


![App Screenshot](Imagegame.png)


## 📧 Author

**Vinay Kumar**  
Feel free to fork, contribute, or reach out with suggestions!







