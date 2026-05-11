# SOC Log Analyzer

Python-based SOC-style log analysis tool for detecting suspicious authentication activity from structured logs.

## Overview

This project simulates a SOC-style workflow by processing authentication logs and identifying suspicious behavior such as:

- Multiple failed login attempts
- Successful logins after repeated failures
- Access from external IP addresses
- Activity outside business hours

The tool was built to strengthen practical cybersecurity and Python skills related to:
- Blue Team operations
- Log analysis
- Event correlation
- Detection engineering
- Security automation

---

## Features

### Failed Login Detection
Detects repeated failed authentication attempts from the same IP address.

### Risk Classification
Classifies suspicious activity based on the number of failed attempts:
- LOW
- MEDIUM
- HIGH

### Successful Login After Failures
Detects successful logins that occur after multiple failed attempts for the same user and IP address.

### External IP Detection
Identifies login attempts originating from external/public IP addresses.

### After-Hours Activity Detection
Flags logins occurring outside normal business hours.

### Modular Architecture
The project is separated into dedicated components:
- Parsing
- Detection logic
- Utilities
- Main execution flow

---

## Technologies Used

- Python 3
- csv module
- ipaddress module
- Dictionaries & Lists
- Modular Python architecture

---

## Project Structure

```text
soc-log-analyzer/
│
├── logs/
│   └── sample_auth_logs.csv
│
├── src/
│   ├── main.py
│   ├── parser.py
│   ├── detections.py
│   └── utils.py
│
└── README.md