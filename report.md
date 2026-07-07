# Secure Coding Review Report

## 1. Vulnerability Identified
* **File:** `vulnerable_app.py`
* **Issue:** Hardcoded credentials and plain-text password comparison. Anyone with access to the source code can find the password.

## 2. Remediation Strategy
* **File:** `secure_app.py`
* **Fix:** Implemented secure credential verification by utilizing SHA-256 password hashing, preventing the password from being stored or exposed in plain text.
