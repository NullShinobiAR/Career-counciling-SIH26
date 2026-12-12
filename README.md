# AI-Enabled Career Counselling

A Streamlit-based career decision-support demo that suggests vocational career pathways from a student's education level, interests, current skills, and training budget. It also presents a basic skill-gap list and family decision-support guidance.

## Features

- Student profile form in the sidebar
- Rule-based matching across seven example career pathways
- Top-three career suggestions with match factors
- Skill-gap checklist for the highest-scoring pathway
- Family decision-support guidance
- Preferred location field (currently collected for future location-aware features)

## Important: how the recommendation works

Despite the project title, this version does **not** call an AI service or use a trained machine-learning model. It uses a transparent, rule-based scoring system:

| Profile match | Score |
|---|---:|
| Main interest matches | 40 |
| Education level matches | 20 |
| Current skill matches | 20 |
| Training budget matches | 10 |

The maximum score is 90. The displayed percentage is a profile-match score, not a probability of getting a job, admission, or a particular salary. Preferred location is collected but is not included in the score because the project does not yet contain verified local course/provider data.

## Project structure

```text
ai-career-counselling/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

## Requirements

- Python 3.9 or newer
- pip
- Internet connection for the initial package installation

## Setup and run

### 1. Download or clone the project

If this project is on GitHub:

```bash
git clone https://github.com/ YOUR-USERNAME / YOUR-REPOSITORY.git
cd YOUR-REPOSITORY
```

Replace the placeholder URL with your actual repository URL. Alternatively, download the ZIP and extract it.

### 2. Create a virtual environment (recommended)

**Windows PowerShell:**

```powershell
python -m venv .venv
.venv\\Scripts\\Activate.ps1
```

**Windows Command Prompt:**

```bat
python -m venv .venv
.venv\\Scripts\\activate.bat
```

**Linux / macOS:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Start the application

```bash
streamlit run app.py
```

Streamlit will print a local URL (normally `http://localhost:8501`). Open it in your browser.

## Customization

- Add or edit career entries in the `CAREERS` list in `app.py`.
- Adjust the weights in `recommend_careers()` to change the matching logic.
- Add verified local institutes, course fees, eligibility criteria, and job-market data before implementing location-aware recommendations.
- If integrating an actual AI/ML model or external API, document the model, data source, privacy handling, and limitations clearly.

## Data and privacy

The current app does not save student profiles to a database. Information entered in the Streamlit session is used to generate the on-screen recommendations. Do not enter sensitive personal information. If persistence, analytics, or third-party AI services are added later, provide an appropriate privacy notice and obtain any required consent.

## Limitations

- The career database contains illustrative pathways, not a complete list of occupations.
- Course names and job titles are examples; they are not endorsements or guarantees.
- The app does not verify institute accreditation, current vacancies, salaries, admissions, or placement outcomes.
- Recommendations should be reviewed with a qualified career counsellor and official education/employment sources.

## License

This project is provided under the MIT License. See [LICENSE](LICENSE). Replace the copyright placeholder with your name or organization before publishing.
