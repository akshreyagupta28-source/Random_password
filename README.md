# Random Password Generator

A simple Python project that generates a secure random password of a user-specified length. The password is created using a combination of uppercase letters, lowercase letters, digits, and special characters.

## Features

- Generates passwords of any length specified by the user.
- Includes:
  - Uppercase letters (A-Z)
  - Lowercase letters (a-z)
  - Numbers (0-9)
  - Special characters (!, @, #, $, etc.)
- Uses Python's built-in `random` and `string` modules.
- Easy to understand and beginner-friendly.

## Technologies Used

- Python 3
- `random` module
- `string` module

## Project Structure

```
Random-Password-Generator/
│
├── password_generator.py
└── README.md
```

## How It Works

1. The user enters the desired password length.
2. The program creates a pool of characters containing:
   - Letters
   - Digits
   - Symbols
3. It randomly selects characters from the pool.
4. The generated password is displayed on the screen.

## Example

### Input

```
Enter the length of password you want: 12
```

### Output

```
Your random password is: aK9@x!Q2#mLp
```

> **Note:** The generated password will be different every time because it is randomly created.

## How to Run

1. Clone the repository:

```bash
git clone https://github.com/your-username/Random-Password-Generator.git
```

2. Navigate to the project folder:

```bash
cd Random-Password-Generator
```

3. Run the program:

```bash
python password_generator.py
```

## Learning Outcomes

Through this project, I practiced:

- User input
- Loops
- String manipulation
- Python modules
- Random number generation
- Building beginner-friendly CLI applications

## Future Improvements

- Ensure at least one uppercase, one lowercase, one digit, and one special character in every password.
- Add password strength validation.
- Allow users to exclude symbols or numbers.
- Save generated passwords to a file.
- Build a graphical user interface (GUI).

## Author

**Shreya Gupta**

---

If you found this project helpful, consider giving it a ⭐ on GitHub.
