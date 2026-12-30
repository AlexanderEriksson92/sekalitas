
import argparse
import getpass
import os
import platform
import sys


# Terminal colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"

# Environment and exit codes
SUPPORTED_OS = ("Linux",)
WORDLIST_PATH = "/usr/share/wordlists/rockyou.txt"
EXIT_INPUT_ERROR = 1
EXIT_ENVIRONMENT_ERROR = 2


# Adds color to terminal output when supported
def color(text, color_code):
    if sys.stdout.isatty() and "NO_COLOR" not in os.environ:
        return f"{color_code}{text}{RESET}"
    return text


# Hides password input
def get_password():
    return getpass.getpass("Enter your password: ")


# Checks password requirements and returns the results
def check_password_strength(password):
    return {
        "At least 12 characters": len(password) >= 12,
        "Uppercase letter": any(c.isupper() for c in password),
        "Lowercase letter": any(c.islower() for c in password),
        "Number": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password)
    }


# Checks that the operating system is supported
def check_operating_system():
    system = platform.system()
    if system not in SUPPORTED_OS:
        return (
            f"Unsupported operating system: {system}. "
            f"Supported: {', '.join(SUPPORTED_OS)}."
        )
    return None


# Checks that Python 3 is available
def check_dependencies():
    if sys.version_info.major < 3:
        return f"Python 3 is required, found {sys.version_info.major}."
    return None


# Checks that the wordlist exists, is a readable regular file and can be opened
def check_wordlist(wordlist_path):
    if not os.path.exists(wordlist_path):
        return f"Wordlist not found: {wordlist_path}"
    if not os.path.isfile(wordlist_path):
        return f"Wordlist path is not a regular file: {wordlist_path}"

    directory = os.path.dirname(wordlist_path) or "."
    if not os.access(directory, os.X_OK):
        return f"Missing search permission for directory: {directory}"
    if not os.access(wordlist_path, os.R_OK):
        return f"Missing read permission for wordlist: {wordlist_path}"

    # os.access is not reliable on all filesystems; verify with a real open()
    try:
        with open(wordlist_path, "r", encoding="utf-8", errors="ignore"):
            pass
    except OSError as exc:
        return f"Cannot read wordlist: {wordlist_path} ({exc.strerror or exc})"
    return None


# Runs all environment checks and returns an error message, or None when OK
def check_environment(wordlist_path=WORDLIST_PATH):
    error = check_operating_system()
    if error:
        return error
    error = check_dependencies()
    if error:
        return error
    return check_wordlist(wordlist_path)


# Searches for the password in the wordlist
def check_rockyou(password, wordlist_path):
    try:
        with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as wordlist:
            for line in wordlist:
                if line.rstrip("\n\r") == password:
                    return True

        return False

    except OSError as exc:
        reason = exc.strerror or str(exc)
        print(
            color(f"Error: Cannot read wordlist '{wordlist_path}': {reason}", RED),
            file=sys.stderr,
        )
        return None


# Main function that runs the program
def main():
    parser = argparse.ArgumentParser(
        description="A Python-based password checker."
    )
    parser.add_argument(
        "--version",
        action="version",
        version="sekalitas 0.1.0"
    )
    parser.parse_args()

    wordlist_path = os.environ.get("WORDLIST_PATH", WORDLIST_PATH)
    if not wordlist_path.strip():
        print(
            color("Error: Environment variable WORDLIST_PATH cannot be empty.", RED),
            file=sys.stderr,
        )
        sys.exit(EXIT_ENVIRONMENT_ERROR)

    environment_error = check_environment(wordlist_path)
    if environment_error:
        print(color(f"Error: {environment_error}", RED), file=sys.stderr)
        sys.exit(EXIT_ENVIRONMENT_ERROR)

    try:
        password = get_password()
    except (EOFError, KeyboardInterrupt):
        print(color("\nError: Password input was cancelled.", RED), file=sys.stderr)
        sys.exit(EXIT_INPUT_ERROR)

    if not password:
        print(color("Error: You must enter a password.", RED))
        sys.exit(EXIT_INPUT_ERROR)

    checks = check_password_strength(password)

    # Collects failed password requirements
    failed_checks = [
        check for check, passed in checks.items() if not passed
    ]

    rockyou_result = check_rockyou(password, wordlist_path)

    if rockyou_result is None:
        sys.exit(EXIT_ENVIRONMENT_ERROR)

    print("\n" + color("=" * 45, CYAN))
    print(color("       SEKALITAS PASSWORD REPORT", CYAN))
    print(color("=" * 45, CYAN))

    print("\nROCKYOU WORDLIST CHECK")

    if rockyou_result is True:
        print(color("FAIL: Password found in rockyou.txt.", RED))
    elif rockyou_result is False:
        print(color("NOT FOUND: Password does not appear in rockyou.txt.", CYAN))
    else:
        print(color("WARNING: Could not check rockyou.txt.", YELLOW))

    print("\nPASSWORD STRENGTH ANALYSIS")

    # Displays each requirement and its result
    for check, passed in checks.items():
        status = color("PASS", GREEN) if passed else color("FAIL", RED)
        print(f"{check}: {status}")

    if failed_checks:
        print(color("\nWHY YOUR PASSWORD IS WEAK:", RED))

        # Explains why each requirement failed
        failure_reasons = {
            "At least 12 characters": "It is shorter than 12 characters.",
            "Uppercase letter": "It does not contain an uppercase letter.",
            "Lowercase letter": "It does not contain a lowercase letter.",
            "Number": "It does not contain a number.",
            "Special character": "It does not contain a special character."
        }

        for check in failed_checks:
            print(color(f"- {failure_reasons[check]}", RED))

    print("\n" + color("-" * 45, CYAN))

    # Determines the overall password result
    if failed_checks or rockyou_result is True:
        print(color("OVERALL RESULT: WEAK PASSWORD", RED))
    elif rockyou_result is None:
        print(color("OVERALL RESULT: INCOMPLETE CHECK", YELLOW))
    else:
        print(color("OVERALL RESULT: MEETS ALL CHECKS", GREEN))

    print(color("=" * 45, CYAN))


# Runs main() when the script is executed directly
if __name__ == "__main__":
    main()