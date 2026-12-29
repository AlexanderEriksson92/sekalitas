# Sekalitas

A Python-based password security checker developed as an educational IT and cybersecurity project.

The application evaluates password strength and checks whether a password appears in the commonly used `rockyou.txt` wordlist.

## Purpose

The goal is to demonstrate password security risks, identify weak passwords, and help users understand the importance of strong password practices.

## Features

- Password strength analysis.
- Checks for at least 12 characters, one uppercase letter, one lowercase letter, one number, and one special character (any non-alphanumeric character).
- Integration with the `rockyou.txt` wordlist.
- Command-line help and version information.

## Requirements

- Python 3
- Kali Linux or another compatible Linux environment.
- `rockyou.txt` wordlist for wordlist checking.

## Installation

Clone the repository:

```bash
git clone https://github.com/AlexanderEriksson92/sekalitas.git
cd sekalitas
```

Ensure Python 3 is installed.

For wordlist functionality, ensure the required wordlist is available in your environment.

## Usage

Run the password checker:

```bash
python3 password_checker.py
```

Show help:

```bash
python3 password_checker.py --help
```

Show version:

```bash
python3 password_checker.py --version
```

## Screenshot

![Program output](screenshot.png)

## Flowchart

![Program flowchart](flowchart.png)

## AI Usage

AI tools have been used during project development to assist with code development, documentation, security review, testing guidance, and GitHub workflow tasks.

AI-generated or AI-assisted changes are reviewed and tested by the developer before being accepted into the project.

AI usage is also documented in individual pull requests.

## Security and Educational Scope

Sekalitas is intended for educational purposes and controlled security testing.

## Future Development

See [VISION.md](VISION.md) for the project's long-term goals and planned improvements.