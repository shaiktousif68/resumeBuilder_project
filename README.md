# ResumeAI - AI-Powered Resume Analyzer

ResumeAI is a comprehensive Flask-based web application that analyzes resumes using AI techniques. It parses resumes, extracts skills, calculates ATS (Applicant Tracking System) scores, checks grammar, and generates detailed reports with interview questions.

## Features

- **User Authentication**: Secure registration and login system
- **Resume Upload**: Support for PDF and DOCX formats
- **Resume Parsing**: Extracts text, sections, and structured data from resumes
- **ATS Score Calculation**: Evaluates resume against ATS requirements
- **Skill Extraction**: Identifies technical and soft skills using NLP
- **Keyword Matching**: Matches resume keywords against job descriptions
- **Grammar Checking**: Detects grammar and spelling issues
- **Section Detection**: Identifies resume sections (experience, education, skills, etc.)
- **Smart Suggestions**: Generates actionable improvement recommendations
- **PDF Reports**: Generates detailed analysis reports
- **Interview Questions**: Generates role-specific interview questions
- **Dashboard**: Visual analytics with charts and statistics

## Project Structure

```
ResumeAI/
│
├── app.py                      # Main Flask application
├── config.py                   # Configuration (DB, secret key, upload paths)
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── .env                        # Environment variables (optional)
│
├── models/                     # Database models
│   ├── __init__.py
│   ├── user.py
│   ├── resume.py
│   ├── skill.py
│   ├── ats_score.py
│   ├── report.py
│   └── job_description.py
│
├── routes/                     # URL routes
│   ├── __init__.py
│   ├── auth.py
│   ├── dashboard.py
│   ├── upload.py
│   ├── analysis.py
│   ├── report.py
│   └── profile.py
│
├── services/                   # Business logic
│   ├── parser.py
│   ├── ats_calculator.py
│   ├── skill_extractor.py
│   ├── keyword_matcher.py
│   ├── grammar_checker.py
│   ├── section_detector.py
│   ├── suggestion_generator.py
│   ├── report_generator.py
│   └── interview_generator.py
│
├── templates/                  # HTML pages
│   ├── base.html
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── upload.html
│   ├── result.html
│   ├── history.html
│   ├── profile.html
│   ├── report.html
│   └── error.html
│
├── static/                     # Static files
│   ├── css/
│   │   ├── style.css
│   │   ├── dashboard.css
│   │   └── responsive.css
│   │
│   ├── js/
│   │   ├── main.js
│   │   ├── upload.js
│   │   ├── dashboard.js
│   │   └── charts.js
│   │
│   ├── images/
│   └── icons/
│
├── uploads/                    # Uploaded resumes
│   ├── pdf/
│   └── docx/
│
├── reports/                    # Generated PDF reports
│
├── database/                   # Database-related files
│   ├── schema.sql
│   └── seed.sql
│
├── utils/                      # Helper functions
│   ├── helper.py
│   ├── validators.py
│   ├── constants.py
│   └── file_handler.py
│
└── tests/                      # Test files
    ├── test_parser.py
    ├── test_ats.py
    └── test_database.py
```

## Installation

### Prerequisites

- Python 3.8+
- pip
- (Optional) wkhtmltopdf for PDF report generation

### Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ResumeAI.git
   cd ResumeAI
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   # On Windows (Command Prompt):
   venv\Scripts\activate.bat

   # On Windows (PowerShell):
   # If you get an error, first run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
   venv\Scripts\Activate.ps1

   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Download spaCy model** (for skill extraction)
   ```bash
   python -m spacy download en_core_web_sm
   ```

5. **Configure environment variables**
   ```bash
   # Copy .env.example to .env and edit values
   cp .env.example .env
   ```

6. **Initialize the database**
   ```bash
   python -c "from app import app; from app import db; app.app_context().push(); db.create_all()"
   ```

7. **Run the application**
   ```bash
   python app.py
   ```

8. **Access the application**
   Open your browser and navigate to: `http://localhost:5000`

## Usage

1. **Register an account** or log in
2. **Upload your resume** (PDF or DOCX format)
3. **Add a job description** (optional, for keyword matching)
4. **View your ATS score** and detailed analysis
5. **Review suggestions** for improvement
6. **Download the PDF report**
7. **Practice with generated interview questions**

## Testing

Run the test suite:

```bash
pytest tests/
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Home page |
| GET/POST | `/auth/register` | User registration |
| GET/POST | `/auth/login` | User login |
| GET | `/auth/logout` | User logout |
| GET | `/dashboard` | User dashboard |
| GET/POST | `/upload` | Resume upload |
| GET | `/analysis/<resume_id>` | Resume analysis |
| GET | `/history` | Upload history |
| GET/POST | `/profile` | User profile |
| GET | `/report/<resume_id>` | View report |
| GET | `/report/<resume_id>/download` | Download PDF report |

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Flask and its ecosystem
- spaCy for NLP capabilities
- PyPDF2 and python-docx for document parsing
- ReportLab for PDF generation