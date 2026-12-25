---
name: security-audit
description: Review Sekalitas code for security weaknesses, unsafe password handling, insecure hashing, and risky external command execution.
---

# Security Audit

Use this skill when reviewing changes to Sekalitas for security issues.

## Review checklist

- Check that passwords are never printed, logged, or stored in plaintext.
- Check that password input is handled safely.
- Identify insecure password hashing practices.
- Check that external commands are executed safely.
- Verify that file paths and wordlist access are handled safely.
- Check that missing dependencies and permission errors are handled clearly.
- Identify exposed secrets or sensitive information.
- Check that error messages do not reveal passwords or other sensitive data.

## Review process

1. Read the relevant code and understand its purpose.
2. Identify potential security weaknesses.
3. Explain each finding and its potential impact.
4. Suggest the smallest appropriate correction.
5. Do not modify code without explicit approval.

## Reporting

Summarize:
- Findings and their severity.
- Relevant files and code locations.
- Recommended corrections.
- Any security concerns that could not be verified.
