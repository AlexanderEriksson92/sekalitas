---
name: python-test-verification
description: Verify Sekalitas Python functionality through tests, acceptance criteria, and error-handling checks.
---

# Python Test Verification

Use this skill when testing or reviewing changes to Sekalitas.

## Verification checklist

- Verify that the intended functionality works.
- Test valid and invalid input.
- Test missing files and dependencies.
- Verify that errors are handled without uncontrolled crashes.
- Check that command-line flags work as expected.
- Verify relevant exit codes.
- Check that passwords are not exposed in output or logs.

## Testing process

1. Read the relevant code and understand the expected behavior.
2. Identify concrete acceptance criteria for the change.
3. Run relevant automated tests.
4. Test important edge cases.
5. Compare actual results against expected results.
6. Report failures clearly.
7. Do not claim that a test passed unless it was executed successfully.

## Reporting

Summarize:
- What was tested.
- Which commands were executed.
- Which tests passed or failed.
- Any remaining issues.
