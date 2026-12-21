import getpass
import argparse
import sys


def get_password():
    password = getpass.getpass("Enter your password: ")
    return password

def check_password_strength(password):
    checks = {
        "At least 12 characters": len(password) >= 12,
        "Uppercase letter": any(c.isupper() for c in password),
        "Lowercase letter": any(c.islower() for c in password),
        "Number": any(c.isdigit() for c in password),
        "Special character": any(not c.isalnum() for c in password)
    }

    return checks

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

    if password == "":
        print("You must enter a password to continue.")
        sys.exit(1)

    checks = check_password_strength(password)

    print("\nPassword strength analysis:")

    for check, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"{check}: {status}")

if __name__ == "__main__":
    main()

