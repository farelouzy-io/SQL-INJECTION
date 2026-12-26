<div align="center">

# SQL Injection Lab

**A local web security practice environment built with Python, Flask, and SQLite.**

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.x-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://www.sqlite.org/)
[![HTML5](https://img.shields.io/badge/HTML5-Interface-E34F26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/en-US/docs/Web/HTML)
[![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/en-US/docs/Web/JavaScript)

</div>

---

## Overview

SQL Injection Lab is a deliberately vulnerable, local-only web application for learning how SQL injection can affect login authentication and how parameterized SQL queries help prevent it.

The application provides a simple institutional-style login page backed by a Python Flask server and a local SQLite database. The lab includes two authentication modes so learners can compare insecure query construction with parameterized queries.

> **Important:** This project is an intentionally vulnerable training lab. Run it only in a local, isolated environment that you control. Do not expose it to the public internet or use it to test systems without explicit authorization.

## Features

- **Institution-style login interface** — a focused login page without a separate dashboard.
- **Vulnerable mode** — demonstrates the risks of directly concatenating user input into SQL statements.
- **Secure mode** — uses parameterized SQL queries as a safer alternative.
- **SQLite storage** — creates a local database and seeds it with sample accounts.
- **Local Flask server** — runs on `127.0.0.1` by default.
- **Resettable lab data** — restores the sample database through the local reset endpoint.

## Technology

| Component | Technology |
| --- | --- |
| Backend | Python |
| Web framework | Flask |
| Database | SQLite |
| Frontend | HTML, CSS, JavaScript |
| Database access | Python `sqlite3` |

## Project Structure

```text
SQL-INJECTION-LAB/
├── app.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── lab.db             # Generated automatically at runtime
```

The `.venv/` virtual environment is local to your machine and should not be committed to GitHub.

## Requirements

- Python 3.10 or newer
- pip
- A terminal environment
- A modern web browser

SQLite is included with Python's standard library, so a separate SQLite server is not required.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/farelouzy-io/SQL-INJECTION-LAB.git
cd SQL-INJECTION-LAB
```


### 2. Create a virtual environment

**Linux / Alpine / Kali Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

If your environment does not support virtual environments yet, install the relevant Python venv package using its operating-system package manager.

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

If you do not have a `requirements.txt` yet, create one containing:

```text
Flask>=3.1,<4.0
```

### 4. Start the application

```bash
python app.py
```

The server should be available at:

```text
http://127.0.0.1:5000
```

Open that address in your browser on the same device.

## Sample Accounts

The initial local database is seeded with these demonstration accounts:

| Username | Password | Role |
| --- | --- | --- |
| `Admin` | `Admin123` | Administrator |
| `Nebula` | `NebulaD123` | User |
| `Guest` | `Guest123` | Guest |

These are disposable lab credentials, not real accounts. Do not reuse them for any other service.

## Learning Notes

### Vulnerable query construction

The vulnerable demonstration builds a SQL statement by inserting user-provided values directly into the query string. This is intentionally unsafe and is included only to demonstrate the underlying weakness.

### Parameterized queries

The secure demonstration passes user input separately from the SQL statement using placeholders. This helps ensure that input is treated as data rather than executable SQL syntax.

For real applications, use parameterized queries consistently, apply proper password hashing, validate input, protect sessions, and follow secure deployment practices.

## Safety and Scope

- Intended for local educational use only.
- Keep the server bound to `127.0.0.1`.
- Do not deploy the vulnerable application to a public server.
- Do not test websites, databases, or accounts that you do not own or have explicit permission to assess.
- Use only the sample data supplied with the lab.

## Author

**Farelouzy**  
GitHub: [@farelouzy-io](https://github.com/farelouzy-io)
Instagram: [@nebula4deep](https://instagram.com/nebula4deep)


## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

**Built for educational security testing.**

</div>
