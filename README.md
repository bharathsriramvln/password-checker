# Password Strength & Hash Checker (`pass_check.py`)

A lightweight Python script to evaluate password strength and generate a SHA-256 hash using only the standard library.

## Features
- Checks length (8+ characters), uppercase, lowercase, digits, and special characters
- Scores the password out of 5 (`Weak`, `Medium`, `Strong`) with feedback on what to add
- Generates the SHA-256 hash using `hashlib`

## Usage
```bash
python3 pass_check.py
```
