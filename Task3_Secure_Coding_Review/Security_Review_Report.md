# Task 3 – Secure Coding Review

## Internship
CodeAlpha Cybersecurity Internship

## Objective
To identify insecure coding practices and improve code security using Python.

## Vulnerability Identified
- Hardcoded credentials in the original program.
- Password visibility during normal input.

## Security Improvements
- Removed hardcoded passwords.
- Used environment variables to store demo credentials.
- Used `getpass` to hide password input.
- Used `secrets.compare_digest()` for safer password comparison.

## Files Included
- `vulnerable_code.py`
- `secure_code.py`
- `Security_Review_Report.md`

## Result
The original program was reviewed, and a more secure demonstration version was developed successfully.

## Conclusion
This task helped me understand common coding vulnerabilities and the importance of secure coding practices.