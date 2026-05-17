# Storyvord Backend Engineering Intern Assessment

This is a simplified backend service for an AI-powered media processing platform. It allows users to submit processing jobs, execute them asynchronously, and retrieve results via APIs.

## Technology Stack

- **Backend Framework:** Django + Django REST Framework
- **Task Queue:** Celery
- **Broker:** Redis
- **Database:** SQLite
- **Authentication:** JWT (via djangorestframework-simplejwt)

## Setup Instructions (Windows)

### Prerequisites

1. Python 3.8+ installed.
2. Redis installed and running.
   - *Since Redis is not natively supported on Windows, it is recommended to use [Redis via WSL (Windows Subsystem for Linux)](https://redis.io/docs/latest/operate/oss_and_stack/install/install-redis/install-redis-on-windows/) or use a third-party Windows port (like Memurai) or run it via Docker (if Docker was allowed, but since it's restricted in this assessment, WSL is the best approach).*
   - **Ensure Redis is running on `localhost:6379`.**

### Installation

1. **Clone the repository or navigate to the project directory:**
   ```bash
   cd path/to/Storyvoid
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment:**
   ```powershell
   .\venv\Scripts\activate
   ```

4. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

5. **Apply database migrations:**
   ```bash
   python manage.py migrate
   ```

### Execution Steps

You will need to open **two** separate terminal windows.

**Terminal 1: Run the Django Development Server**
```powershell
.\venv\Scripts\activate
python manage.py runserver
```

**Terminal 2: Run the Celery Worker**
```powershell
.\venv\Scripts\activate
celery -A core worker -l INFO --pool=solo
```
*Note: `--pool=solo` is used here because the default process pool in Celery does not work reliably on Windows out of the box.*

---

## API Endpoints

### Authentication

- **POST `/api/register/`**: Register a new user.
  - Body: `{"username": "user1", "password": "password123", "email": "user@example.com"}`
- **POST `/api/token/`**: Obtain JWT tokens.
  - Body: `{"username": "user1", "password": "password123"}`
  - Returns: `{"access": "...", "refresh": "..."}`
- **POST `/api/token/refresh/`**: Refresh access token.

### Tasks (Requires Authentication header: `Bearer <access_token>`)

- **POST `/api/tasks/`**: Submit a new task.
  - Body:
    ```json
    {
      "task_type": "mock_summarization",
      "input_data": {
        "text": "This is a very long text that needs to be summarized by the AI."
      }
    }
    ```
    *Available task types: `mock_summarization`, `mock_sentiment_analysis`, `mock_image_caption`.*
  - To simulate a failure and retry, add `"simulate_error": true` to `input_data`.

- **GET `/api/tasks/`**: List all tasks for the logged-in user.

- **GET `/api/tasks/<uuid>/`**: Retrieve a specific task by its ID to check its status (`PENDING`, `IN_PROGRESS`, `COMPLETED`, `FAILED`) and `result_data`.

## Delivery Overview

- Mock background tasks use Celery to simulate delay and mock responses.
- Graceful error handling and retries are implemented.
