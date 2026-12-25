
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


def check_rockyou(password, wordlist_path):
    try:
        with open(wordlist_path, "r", encoding="utf-8", errors="ignore") as wordlist:
            for line in wordlist:
                if line.rstrip("\n\r") == password:
                    return True

        return False

    except FileNotFoundError:
        print(f"Error: Wordlist not found: {wordlist_path}")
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

    if password == "":
        print("You must enter a password to continue.")
        sys.exit(1)

    checks = check_password_strength(password)

    wordlist_path = "/usr/share/wordlists/rockyou.txt"
    rockyou_result = check_rockyou(password, wordlist_path)

    if rockyou_result is True:
        print("WARNING: Password found in rockyou.txt!")
    elif rockyou_result is False:
        print("Password not found in rockyou.txt.")

    print("\nPassword strength analysis:")

    for check, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"{check}: {status}")


if __name__ == "__main__":
    main()
