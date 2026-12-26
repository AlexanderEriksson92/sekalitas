
import argparse
import getpass
import os
import sys


GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
RESET = "\033[0m"


def color(text, color_code):
    if sys.stdout.isatty() and "NO_COLOR" not in os.environ:
        return f"{color_code}{text}{RESET}"
    return text


def get_password():
    return getpass.getpass("Enter your password: ")


def check_password_strength(password):
    return {
        "At least 12 characters": len(password) >= 12,
        "Uppercase letter": any(c.isupper() for c in password),
        "Lowercase letter": any(c.islower() for c in password),
        "Number": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password)
    }


def check_rockyou(password, wordlist_path):
    try:
        with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as wordlist:
            for line in wordlist:
                if line.rstrip("\n\r") == password:
                    return True

        return False

    except FileNotFoundError:
        return None
    except PermissionError:
        return None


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

    password = get_password()

    if not password:
        print(color("Error: You must enter a password.", RED))
        sys.exit(1)

    checks = check_password_strength(password)
    failed_checks = [
        check for check, passed in checks.items() if not passed
    ]

    wordlist_path = "/usr/share/wordlists/rockyou.txt"
    rockyou_result = check_rockyou(password, wordlist_path)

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

    for check, passed in checks.items():
        status = color("PASS", GREEN) if passed else color("FAIL", RED)
        print(f"{check}: {status}")

    if failed_checks:
        print(color("\nWHY YOUR PASSWORD IS WEAK:", RED))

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

    if failed_checks or rockyou_result is True:
        print(color("OVERALL RESULT: WEAK PASSWORD", RED))
    elif rockyou_result is None:
        print(color("OVERALL RESULT: INCOMPLETE CHECK", YELLOW))
    else:
        print(color("OVERALL RESULT: MEETS ALL CHECKS", GREEN))

    print(color("=" * 45, CYAN))


if __name__ == "__main__":
    main()
