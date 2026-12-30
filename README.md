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

### Interactive password input

Before prompting for a password, the script checks the environment: supported operating system (Linux), Python 3, and that the wordlist file exists and is readable. If an environment check fails, the script prints an `Error: ...` message to `stderr` and exits with code `2` without prompting.

When the environment check passes, you are prompted with `Enter your password:`. The password is read interactively with Python's `getpass` module, so typed characters are not echoed in the terminal and the password is never printed or logged.

The script then runs the password strength checks and searches for the password in the wordlist, ending with `OVERALL RESULT: MEETS ALL CHECKS` or `OVERALL RESULT: WEAK PASSWORD`. Completing a check exits with code `0` even when the password is rated weak.

### Command-line options

- `--help` (or `-h`): Prints the usage summary and available options, then exits immediately with code `0` without checking the environment or prompting for a password.
- `--version`: Prints `sekalitas 0.1.0`, then exits immediately with code `0` without checking the environment or prompting for a password.
- Unknown flags or positional arguments are rejected with a usage error on `stderr` and exit code `2`.

Examples:

```bash
python3 password_checker.py --help
python3 password_checker.py --version
```

There is no command-line flag for passing a password; passwords are always entered interactively.

### Wordlist path and environment variables

By default the script uses the hardcoded wordlist path `/usr/share/wordlists/rockyou.txt`. On Kali Linux the wordlist is often installed compressed as `rockyou.txt.gz`; decompress it first (for example `sudo gunzip /usr/share/wordlists/rockyou.txt.gz`) or point `WORDLIST_PATH` to an uncompressed wordlist.

- `WORDLIST_PATH` (optional): Overrides the default wordlist path and is validated by the environment check.
  - Unset: the default `/usr/share/wordlists/rockyou.txt` is used.
  - Empty or only whitespace: the script prints `Error: Environment variable WORDLIST_PATH cannot be empty.` to `stderr` and exits with code `2`.
  - Points to a missing file, a directory/non-regular file, or a file without read/search permissions: the script prints the specific wordlist error (including the attempted path) to `stderr` and exits with code `2`.

  Example using a custom wordlist location:

  ```bash
  WORDLIST_PATH="/path/to/rockyou.txt" python3 password_checker.py
  ```

- `NO_COLOR` (optional): If present in the environment, disables ANSI color codes in the output. This is a display setting only and never causes an error.

### Exit codes

| Exit code | Meaning |
|---|---|
| `0` | Check completed (`MEETS ALL CHECKS` or `WEAK PASSWORD`), or `--help` / `--version` displayed successfully. |
| `1` | Input error: empty password (`Error: You must enter a password.`) or cancelled input via `Ctrl+C` / EOF (`Error: Password input was cancelled.`). |
| `2` | Environment error (unsupported OS, Python < 3, invalid/empty `WORDLIST_PATH`, unreadable wordlist, or wordlist read error during lookup) or invalid command-line arguments (usage error from `argparse`). |

Errors and cancellation messages are written to `stderr`, except the empty-password message (`Error: You must enter a password.`), which is currently written to `stdout`.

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