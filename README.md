# JobTrack – Job Application Tracker

A simple, responsive web app to organize your job search. Add applications, track their status, and view a quick dashboard of your progress.

## Features
- Add a job application with company, role, date, status, and notes
- Update application status (Applied, Interview, Selected, Rejected)
- Delete applications
- Dashboard statistics
- SQLite database storage
- Responsive layout for desktop and mobile

## Tech Stack
- Python
- Flask
- SQLite
- HTML, CSS

## Run locally

1. Clone or download this repository.
2. Create and activate a virtual environment (recommended).
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   python app.py
   ```

5. Open http://127.0.0.1:5000 in your browser.

The SQLite database (`jobtrack.db`) is created automatically the first time the app starts.

## Project structure

```text
JobTrack/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── static/
│   └── style.css
└── templates/
    └── index.html
```

## Future improvements
- Search and filter applications
- Interview reminders
- Export application history to CSV
- User accounts and authentication

---
Built as a beginner-friendly full-stack portfolio project.
