# RISUKA SPORT V1 — Full-Stack Web Application

A Full-Stack Web Application for a Sports Equipment Business.

## Project Overview

RISUKA SPORT V1 is a practical full-stack web development project designed for a sports equipment business.

The application integrates a frontend website with a Python backend, Flask framework, and local SQLite database.

The project was developed to implement and test core web application functionality, including reseller registration, administrator approval, reseller verification, and product order submission.

## Technologies Used

- HTML5
- CSS3
- JavaScript
- Python
- Flask
- SQLite
- REST API
- Visual Studio Code
- Git and GitHub

## Features

The application includes:

- Sports business website interface
- Frontend and backend integration
- Flask-based backend server
- Local SQLite database
- REST API communication
- Reseller registration
- Administrator reseller approval
- Reseller verification using name and unique code
- Restricted order access for unverified resellers
- Product order submission

## Reseller Workflow

The reseller workflow has been implemented and tested in a local development environment.

1. Prospective reseller submits a registration form.
2. Registration is recorded with PENDING status.
3. Administrator reviews and approves or rejects the registration.
4. Approved reseller verifies their identity using their registered name and unique code.
5. Product ordering becomes available after successful verification.
6. Unverified resellers cannot submit product orders.

## Project Structure

```text
RISUKA-SPORT-WEB/
├── assets/
├── .vscode/
├── app.py
├── database.db
├── index.html
├── script.js
├── style.css
├── JALANKAN_RISUKA.bat
├── README.md
└── Pengingat_Alamat_Lokal_RISUKA_SPORT.docx
```

## Running Locally

The application is designed to run in a local development environment.

**Option 1: Using the startup file**

Run:

```text
JALANKAN_RISUKA.bat
```

**Option 2: Using Python**

Run:

```bash
python app.py
```

Local development URL:

```text
http://127.0.0.1:5000/
```

## Development Status

**Version:** 1.0

**Status:** Local functional testing completed.

The application has been successfully launched and tested in a local environment.

The reseller registration, administrator approval, unique-code verification, order access restriction, and product order workflow have been tested successfully.

Further improvements, security reviews, and production deployment assessments remain part of future development.

## Development Approach

This project was developed through hands-on practice using Visual Studio Code, with AI assistance as a supporting tool for selected development tasks.

The development process focused on understanding frontend structure, backend integration, API communication, database management, and practical full-stack application workflows.

## Author

**RISUKA DIGITAL**

GitHub: https://github.com/risukadigital
