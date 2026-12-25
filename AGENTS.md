# AGENTS.md

## Project overview
Sekalitas is a Python-based password security checker.

The project checks password strength, compares passwords against the rockyou.txt wordlist, and demonstrates password hash testing with Hashcat.

## Project structure
- `password_checker.py` – Main application.
- `skills/` – Reusable instructions for AI agents.
- `tests/` – Automated tests.
- `README.md` – Project documentation.
- `VISION.md` – Long-term project goals.

## Coding standards
- Use Python 3.
- Write clear, readable and maintainable code.
- Use descriptive function and variable names.
- Handle errors explicitly.
- Avoid unnecessary dependencies.
- Keep functions focused on one task.

## Security requirements
- Never print or log passwords.
- Never store passwords in plaintext.
- Do not use real user passwords for Hashcat demonstrations.
- Only test hashes created specifically for this project.
- Handle external commands and file paths safely.

## Working instructions
- Read relevant code before making changes.
- Follow the existing project structure.
- Make focused changes that address the requested task.
- Do not introduce unrelated features or refactor unnecessarily.
- Run relevant tests after changes.
- Explain what was changed and report test results.
- Do not claim that tests passed unless they were actually executed.

## Agent Skills
Use the relevant Skill when performing its corresponding task:
- `skills/security-audit/SKILL.md` for security reviews.
- `skills/python-test-verification/SKILL.md` for test verification.
