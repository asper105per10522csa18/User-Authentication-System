# Apollo – Login & Signup System

A desktop login system built with **Python Tkinter** and **SQLite**.
Users can create an account, log in, and reset a forgotten password.

## Features
- **Sign up** with username, date of birth, email and password (with confirm-password check)
- **Password rule:** more than 5 and at most 10 characters
- **Log in** by checking username and password against the database
- **Show / Hide** button for the password box
- **Forgot password** window to set a new password using username and date of birth
- Message boxes for success and error cases

> The "Log in With Google" text is only part of the page design. It is not real Google sign-in.

## Technologies
| Technology | Use |
|---|---|
| Python 3 | Main language |
| Tkinter | Windows, labels, entry boxes, buttons, message boxes |
| SQLite (`sqlite3`) | Stores user accounts in `DETAIL.db` |

No extra packages are needed. Tkinter and SQLite come with Python.

## Database
File: `DETAIL.db`, table: `DATA_EMPLOYEE`

| Column | Description |
|---|---|
| USERNAME | User name |
| DATA | Date of birth |
| EMAILID | Email address |
| PASSWORD | Password |

## How to run
1. Install Python 3 from https://www.python.org/downloads/
2. Download or clone this repository
3. Create the empty database (once):
   ```
   python setup_db.py
   ```
4. Start the application:
   ```
   python projectapollo1.py
   ```

## Project files
```
projectapollo1.py   Main application (login, signup, forgot password)
setup_db.py         Creates the empty DETAIL.db database
.gitignore          Keeps the database and cache files out of GitHub
README.md           Project description
```

## Known limitations
- Passwords are stored as plain text (for learning purposes). A real system should store hashed passwords.
- `DETAIL.db` is not included in this repository because it contains user data. Run `setup_db.py` to create a new one.

## Author
Gurudev K – MCA, Karpagam College of Engineering
