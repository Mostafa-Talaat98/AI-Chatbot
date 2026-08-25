# 🧠 Next-Gen Django AI Chatbot

[![Django Version](https://img.shields.io/badge/Django-5.2%2B-092E20?style=for-the-badge&logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python Version](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![OpenAI SDK](https://img.shields.io/badge/OpenAI%20SDK-v2.0%2B-412991?style=for-the-badge&logo=openai&logoColor=white)](https://platform.openai.com/docs/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)

A modern, responsive, and lightweight AI chatbot application built on **Django 5.2+** and powered by the latest **OpenAI Responses API** (v2.0+ SDK). This project serves as an ideal template for developers looking to integrate state-of-the-art conversational agents into Python web applications.

---

## 🌟 Visual Showcase

![Chatbot Demo](django-ai-chatbot-main/screenshot/Screenshot%20from%202025-11-10%2008-05-39.png)

---

## 🚀 Key Features

*   **Premium UI/UX:** A fully responsive chat interface featuring smooth gradient backgrounds, elegant message bubbles, custom avatars, and a real-time animated typing indicator.
*   **Next-Generation OpenAI SDK Integration:** Leverages the modern, agent-centric **Responses API** (`client.responses.create`) instead of the legacy chat completions endpoint, enabling direct output extraction and advanced utility support.
*   **Flexible Chat Roles:** Choose between multiple system personality presets (*Default Helpful Assistant*, *Developer*, or *Assistant*) or enter custom system instructions dynamically directly from the UI.
*   **Secure Config & Dotenv Setup:** Keeps critical API keys and credentials safe using django-dotenv/python-dotenv environment configurations.
*   **Robust AJAX/Fetch Pipeline:** Implements clean asynchronously-driven text transmission with automatic CSRF token protection.

---

## 🛠️ Tech Stack

*   **Backend:** [Django 5.2+](https://www.djangoproject.com/) (Python 3.10+)
*   **AI Engine:** [OpenAI Python SDK](https://github.com/openai/openai-python) (Using the modern Responses API)
*   **Frontend:** HTML5, CSS3 (Custom Variables, Flexbox, Animations), JavaScript (Fetch API)
*   **Environment Config:** `python-dotenv` & `django-dotenv`
*   **Database:** SQLite (default, migration-ready)

---

## 📂 Project Structure

The project has a clean, decoupled Django application layout:

```text
django-ai-chatbot-main/
│
├── django-ai-chatbot-main/           # Django Project Root
│   ├── chat/                         # Main Chat Application
│   │   ├── migrations/               # Database Migrations
│   │   ├── admin.py                  # Django Admin Registration
│   │   ├── apps.py                   # App Configuration
│   │   ├── models.py                 # Chat/Conversation Models (ready to extend)
│   │   ├── urls.py                   # Chat App URL Mappings
│   │   └── views.py                  # Chatbot Request/Response Logic & AI pipeline
│   │
│   ├── chatbot/                      # Django Core Project Config
│   │   ├── settings.py               # Main Project Settings
│   │   ├── urls.py                   # Core URL Routing
│   │   ├── wsgi.py / asgi.py         # App Servers Entrypoints
│   │   └── __init__.py
│   │
│   ├── static/                       # Static Assets
│   │   └── style.css                 # Custom Styling and Animations
│   │
│   ├── templates/                    # HTML Templates
│   │   └── chat.html                 # Chat Interface & JavaScript Client
│   │
│   ├── screenshot/                   # UI Assets
│   ├── .env.sample                   # Template for Environment Variables
│   ├── .gitignore                    # Version Control Exclusions
│   ├── db.sqlite3                    # Local SQLite Database
│   ├── manage.py                     # Django Command-Line Utility
│   └── requirements.txt              # Project Dependencies
│
└── README.md                         # Workspace Documentation (This File)
```

---

## ⚙️ Installation & Quickstart

Follow these steps to set up and run the chatbot locally:

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/X-astro/simple-chatbot-django.git
cd simple-chatbot-django
```

### 2️⃣ Create and Activate a Virtual Environment
*   **On macOS/Linux:**
    ```bash
    python -m venv venv
    source venv/bin/activate
    ```
*   **On Windows (PowerShell):**
    ```powershell
    python -m venv venv
    .\venv\Scripts\Activate.ps1
    ```

### 3️⃣ Install Dependencies
```bash
pip install -r django-ai-chatbot-main/requirements.txt
```

### 4️⃣ Configure Environment Variables
1. Navigate into the Django project directory:
   ```bash
   cd django-ai-chatbot-main
   ```
2. Copy the sample environment file to create a `.env` file:
   ```bash
   cp .env.sample .env
   ```
3. Open the `.env` file and insert your OpenAI API Key:
   ```env
   OPENAI_API_KEY=sk-proj-yourActualOpenAIApiKeyHere...
   ```

### 5️⃣ Run Migrations
Initialize the local database:
```bash
python manage.py migrate
```

### 6️⃣ Start the Development Server
```bash
python manage.py runserver
```
Open your browser and navigate to: **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)** 🎉

---

## 💡 How it Works (Under the Hood)

### 1. Frontend Interaction
The browser loads [`chat.html`](file:///c:/Projects/Django-Projects/django-ai-chatbot-main/django-ai-chatbot-main/templates/chat.html). When a user submits a message, JavaScript:
*   Collects the user's text and selected assistant role preset.
*   Triggers an animated typing indicator.
*   Performs an asynchronous POST request using `fetch` with the CSRF token included in headers.

### 2. Backend Orchestration
Inside [`chat/views.py`](file:///c:/Projects/Django-Projects/django-ai-chatbot-main/django-ai-chatbot-main/chat/views.py), Django receives the request:
*   Checks for the safety of inputs.
*   Resolves the target chatbot role (system instruction context).
*   Interfaces with the OpenAI API using the modern SDK.

### 3. Next-Gen OpenAI SDK Usage
Instead of legacy completions, the project utilizes the streamlined **Responses API**:

```python
from openai import OpenAI

# Initialize the OpenAI Client
client = OpenAI(api_key=os.getenv('OPENAI_API_KEY'))

# Call the Responses API
response = client.responses.create(
    model="gpt-4",
    input=[
        {
            "role": role_message,  # Configured system instructions / role
            "content": user_message
        },
    ]
)

# Extract response text directly using the output_text attribute
reply = response.output_text
```

This structure removes the complex legacy parsing (`response.choices[0].message.content`) and offers direct integration hooks for agentic tasks.

---

## ⚙️ Configuration Reference

You can configure the behavior of the application through the `.env` file or environment variables:

| Variable | Required | Default Value | Description |
| :--- | :--- | :--- | :--- |
| `OPENAI_API_KEY` | **Yes** | *None* | Your secret OpenAI API key. |
| `DEBUG` | No | `True` | Django debug mode flag. |
| `DEFAULT_BOT_ROLE` | No | `""` (Empty string) | Fallback system instruction role if none is sent from the UI. |

---

## 🚀 Future Roadmap & Enhancements

Want to build on top of this template? Here are excellent ways to scale it up:

*   **💾 Database History Persistence:** Add a `Message` and `Conversation` database model to store messages per user session in SQLite/PostgreSQL.
*   **⚡ Real-Time Streaming:** Switch from HTTP Fetch to WebSockets using **Django Channels** to stream responses token-by-token.
*   **🔒 User Authentication:** Integrate Django's built-in authentication system (`django.contrib.auth`) to restrict access and isolate chat histories.
*   **🛠️ Tool Call Integration:** Take advantage of the Responses API's native capability to run custom Python functions, search files, or access external APIs.

---

## 🤝 Contributing

Contributions make the open-source community an amazing place to learn and create.
1. Fork the Project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📜 License

Distributed under the **MIT License**. See `LICENSE` for more information.

**Author:** [Astro X](https://github.com/X-astro)  
*Crafted with 💖 for Django developers.*
