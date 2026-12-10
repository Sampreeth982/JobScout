# 🚀 JobScout – AI Job Search & Career Assistant

JobScout is an AI-powered job search assistant that helps users discover relevant job opportunities through natural-language queries. It uses Google Gemini and LangChain to understand job requirements, retrieve listings, and filter results based on skills, location, experience, and job type.

## ✨ Features

- **AI-Powered Job Search:** Search for jobs using natural-language queries.
- **Smart Job Filtering:** Refine job listings based on skills, location, experience level, and job type.
- **Live Job Listings:** Retrieve job opportunities through the JSearch API.
- **User Preference Memory:** Store and retrieve user preferences using PostgreSQL.
- **Interactive Chat Interface:** Search for jobs through a user-friendly Gradio interface.
- **Structured Job Results:** Display job titles, companies, locations, experience, salary information, and application links when available.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini | Large Language Model |
| LangChain | AI agent and tool orchestration |
| Gradio | Interactive web interface |
| PostgreSQL | User preference storage |
| JSearch API | Job listing retrieval |
| Git & GitHub | Version control |

## 🏗️ Project Architecture

```text
                  User
                   |
                   v
             Gradio Interface
                   |
                   v
             LangChain Agent
                   |
             Google Gemini
                   |
          +--------+--------+
          |                 |
          v                 v
     JSearch API       User Memory
          |             PostgreSQL
          v
     Job Listings
          |
          v
     Job Filtering
          |
          v
     Formatted Results
          |
          v
       User Interface
```

## 📂 Project Structure

```text
JobScout/
│
├── agent.py           # AI agent and job search workflow
├── app.py             # Gradio chat interface
├── database.py        # PostgreSQL database operations
├── filters.py         # Job filtering functions
├── requirements.txt   # Python dependencies
├── .gitignore         # Files excluded from Git
└── README.md          # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Sampreeth982/JobScout.git
cd JobScout
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project directory.

Add the required credentials and configuration values used by the application:

- Google Gemini API key
- JSearch API key
- PostgreSQL database connection settings

**Note:** Keep your `.env` file private. Never upload API keys or database credentials to GitHub.

### 5. Configure PostgreSQL

Make sure PostgreSQL is installed and running. Create and configure the database using the connection settings expected by `database.py`.

### 6. Run JobScout

```bash
python app.py
```

Open the local Gradio URL displayed in your terminal, usually:

```text
http://127.0.0.1:7860
```

## 💬 Example Queries

Try searching with natural-language queries such as:

- Find Python jobs in Hyderabad for freshers.
- Find Java jobs in Bangalore.
- Find Generative AI jobs in Hyderabad.
- Find full-time Python jobs in Hyderabad.

## 🔮 Future Improvements

- Resume-based job recommendations.
- Job matching and relevance scoring.
- Application tracking dashboard.
- Additional job sources and integrations.

## 👨‍💻 Author

**Sampreeth**

GitHub: [@Sampreeth982](https://github.com/Sampreeth982)

---

⭐ If you find this project interesting, consider giving the repository a star!