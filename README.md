<h1 align="center">Quizly</h1>

<p align="center">
  <em>Quizly is the backend for a quiz generation platform. Users can provide a YouTube video URL, the audio is downloaded and transcribed, and an interactive quiz with 10 multiple-choice questions is automatically generated.
Built with Django and Django REST Framework (DRF), the project uses JWT authentication stored in cookies for secure sessions.</em>
  <br>
</p>

<p align="center">
  <a href="https://www.python.org/"><img src="https://img.shields.io/badge/Python-3.13.2-blue?logo=python&logoColor=white" alt="Python version"></a>
  <a href="https://www.djangoproject.com/"><img src="https://img.shields.io/badge/Django-5.2.8-success?logo=django&logoColor=white" alt="Django version"></a>
  <a href="https://www.django-rest-framework.org/"><img src="https://img.shields.io/badge/DRF-3.16.1-red?logo=django&logoColor=white" alt="DRF version"></a>
</p>

<hr>

## 🔧 Features

- User registration and login with JWT (stored in secure cookies)
- YouTube URL validation
- Automatic audio download from YouTube
- Audio transcription with OpenAI Whisper
- Quiz generation with Google Gemini (10 questions, 4 options each)
- Full CRUD functionality for quizzes
- Role-based access: users can only access their own quizzes

---

## 🚀 Tech Stack

- **Python** 3.13.2
- **Django** 5.2.8
- **Django REST Framework (DRF)**
- **Django SimpleJWT** (with cookie support)
- **yt-dlp** (for audio download)
- **Whisper** (for transcription)
- **Google Gemini API** (for quiz generation)
- **SQLite** (for development)
- **python-dotenv** (for API key management)

---

## 📁 Project Structure

```text
quizly/
├── auth_app/         # Registration, login, JWT cookie handling
├── quizz_app/        # Transcription, quiz generation, CRUD
├── core/             # Settings, routing
├── manage.py
└── db.sqlite3
```

---

## 📦 Installation

1. **Clone the repository**
```bash
git clone https://github.com/MarcoAlber/Quizly.git .
```

2. **Create and activate a virtual environment**
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**
```bash
Copy the example file and create your own .env:

cp .env.example .env

Open .env and fill in your values:

GEMINI_API_KEY=your_api_key_here

⚠️ .env is ignored by Git and should never be committed.
.env.example remains in the repo as a reference for required variables.
```

5. **Apply migrations**
```bash
python manage.py migrate
```

6. **Make migrations**
```bash
python manage.py makemigrations
```

7. **Run the development server**
```bash
python manage.py runserver
```

---

## 🔑 API Endpoints

Authentication
| Method | Endpoint             | Description                                    |
| ------ | -------------------- | ---------------------------------------------- |
| POST   | `/api/registration/` | Register a new user                            |
| POST   | `/api/login/`        | Login, sets access & refresh tokens in cookies |
| POST   | `/api/refresh/`      | Refresh token using cookie                     |
| POST   | `/api/logout/`       | Logout, deletes cookies                        |


Quizzes
| Method | Endpoint             | Description                            |
| ------ | -------------------- | -------------------------------------- |
| POST   | `/api/transcribe/`   | Create a new quiz from a YouTube video |
| GET    | `/api/quizzes/`      | List all quizzes of the logged-in user |
| GET    | `/api/quizzes/{id}/` | Retrieve quiz details                  |
| PATCH  | `/api/quizzes/{id}/` | Update a quiz                          |
| DELETE | `/api/quizzes/{id}/` | Delete a quiz                          |

---

## 🥪 Testing (optional)

If you have tests in place, run:
```bash
python manage.py test
```

---

## ⚙️ Requirements

    asgiref==3.11.0
    Django==5.2.8
    django-cors-headers==4.9.0
    djangorestframework==3.16.1
    djangorestframework-simplejwt==5.5.1
    google-auth==2.43.0
    google-genai==1.52.0
    networkx==3.6
    numpy==2.3.5
    openai-whisper==20250625
    python-dotenv==1.2.1
    sqlparse==0.5.3
    sympy==1.14.0
    torch==2.9.1
    tzdata==2025.2
    yt-dlp==2025.11.12

---

## 📌 Notes

- SQLite is used in development; for production, switch to PostgreSQL or another robust database.
- Whisper is currently configured with the tiny model for performance.
- Gemini generates strictly valid JSON for quizzes (title, description, 10 questions).
- JWT tokens are stored in cookies (HttpOnly, Secure, SameSite=Lax) for safer authentication.

---

## 📨 Contact

For questions, issues, or contributions, feel free to open an issue or contact the maintainer.

---

## 📄 License

This project is licensed under the MIT License. See the LICENSE file for details.