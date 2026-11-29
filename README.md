# Student Success AI — Lab #9

**Student:** Aizaz Khan  
**Course:** Programming for AI  
**Project:** AI-Based Student Dropout Risk Prediction System

## Project overview
A Streamlit prototype for exploring student dropout risk. It includes separate signup and login workflows, SQLite database storage, password hashing, an overview dashboard, and a simulated risk assessment.

## Dataset
Proposed public dataset: [UCI Predict Students' Dropout and Academic Success](https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success). It contains student-related academic and demographic indicators and supports a future classification project. Download and inspect the dataset before model development.

## Current scope
This lab implements the initial dashboard only. Risk estimates are simulated with a transparent rule-based demonstration; no trained ML model is claimed.

## Installation
Use the Python virtual environment created for the course (Lab 8), or create one:

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
streamlit run app.py
```
Open the local URL shown by Streamlit. Create an account on the signup tab, then log in.

## Project structure
```text
aizaz_khan_lab9/
├── app.py
├── auth.py
├── dashboard.py
├── requirements.txt
├── README.md
├── .gitignore
├── data/                 # SQLite DB is generated here at runtime
└── screenshots/          # report preview images
```

## Security notes
Passwords are salted and hashed using PBKDF2-HMAC-SHA256; plain-text passwords are not stored. The SQLite database is excluded from Git. Never commit real user records, credentials, `.env` files, or virtual environments.

## GitHub submission
Create a **public** GitHub repository, upload the project source (not the database or virtual environment), and paste the repository URL into your submission. A repository cannot be published from this package without access to your GitHub account.
