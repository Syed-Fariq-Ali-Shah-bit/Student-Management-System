# Student Management System

A simple web-based Student Management System built with **Python and Flask**. It allows users to manage student records, search for students, update or delete information, and analyze student performance.

## Features

- **Add Students:** Store student names, ages, and marks.
- **View Students:** Display all saved student records in a table.
- **Search Students:** Find a student using their name.
- **Update Records:** Modify a student's age and marks.
- **Delete Records:** Remove a student from the system.
- **Student Analysis:** View statistics about student performance, including:
  - Total number of students
  - Average marks
  - Highest and lowest marks
  - Students scoring above average
  - Students at or above average
  - Students below average

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Jinja2
- CSV for data storage

## Project Structure

```text
SMS_Fariq/
│
├── app.py
├── students.csv
├── requirements.txt
├── .gitignore
│
├── static/
│   └── style.css
│
└── templates/
    ├── base.html
    ├── index.html
    ├── students.html
    ├── search.html
    ├── update.html
    ├── delete.html
    └── analysis.html
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_REPOSITORY_URL
cd SMS_Fariq
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the virtual environment**

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the application**

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

## Data Storage

Student records are stored in `students.csv`.

Each record contains three fields:

| Field | Description |
|---|---|
| name | Student's name |
| age | Student's age |
| mark | Student's marks |

The application reads and updates the CSV file when student records are added, modified, or deleted.

## Student Performance Analysis

The analysis page calculates statistics from the stored student records.

**Note:** The current implementation uses the class average as the passing threshold. Students scoring equal to or above the average are classified as passing, while students below the average are classified as failing.

## Current Limitations

- Student records are stored in a CSV file rather than a database.
- Students are identified by their names rather than unique IDs.
- Backend input validation can be improved.
- The application is intended as a learning project and is not configured for production deployment.

## Future Improvements

- Integrate SQLite or another relational database.
- Add unique student IDs.
- Improve input validation and error handling.
- Add charts and graphical performance reports.
- Improve the user interface and mobile responsiveness.
- Add user authentication.

## Syed Fariq Ali Shah

**Python and Flask Learning Project**

A practical project demonstrating Python programming, Flask web development, HTML, CSS, file handling, and basic data analysis.
