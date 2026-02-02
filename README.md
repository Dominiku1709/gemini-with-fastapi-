# FastAPI Gemini AI

A simple FastAPI project that demonstrates how to build an API server for an AI application using **Google Gemini**.

This project exposes a `/chat` endpoint that accepts a prompt and returns an AI-generated response, with optional authentication and rate limiting.

---

## Setting Up

### 1. Create a Virtual Environment

```bash
python3.10 -m venv venv
```

#### Linux / macOS:
```
source venv/bin/activate
```
#### Windows:
```
venv\Scripts\Activate.ps1
```
### 2. Install dependencies
```
pip install -r requirements.txt
```
### 3. Set Gemini API key
```
Get your key from: https://aistudio.google.com/app/apikey
```

## Use "REAL_GEMINI_API_KEY" as the environment variable.
### Linux / macOS:
```
export REAL_GEMINI_API_KEY=your_gemini_api_key
```
### Windows:
```
$env:REAL_GEMINI_API_KEY="your_gemini_api_key"
```
---

# Run the Server
```
uvicorn src.main:app --reload
```
#### API base URL::
```
http://127.0.0.1:8000
```

# API Usage

## Unauthenticated request (global rate limit)
```
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{"prompt":"Why is the sky blue?"}'
```

## Authenticated request (higher rate limit)
```
curl -X POST "http://127.0.0.1:8000/chat" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_GENERATED_TOKEN" \
  -d '{"prompt":"Why is the sky blue?"}'
```

"Unauthenticated request" is recommended if you want a quicker test.

# Generate Test JWT
Use https://jwt.io/

- Algorithm: HS256
- Secret: a-string-secret-at-least-256-bits-long

## Payload example:
```
{
  "sub": "testuser",
  "name": "John Doe",
  "iat": 1516239022
}
```

# FastAPI Docs
## Open in browser:
```
http://127.0.0.1:8000/docs
```

# Configuration
- System prompt: `src/prompts/system_prompt.md`
- Rate limiting: `src/auth/throttling.py`

---
# Project Structure
```src/
├─ main.py
├─ ai/
│  ├─ base.py
│  └─ gemini.py
├─ prompts/system_prompt.md
└─ auth/
   ├─ dependencies.py
   └─ throttling.py
```

# Notice
To use a different AI, you would create a new class that inherits from `AIPlatform` and implement the `chat` method. Then, you would update `src/main.py` to use your new AI class.

This project was built by following and adapting concepts from the following tutorial: https://www.youtube.com/watch?v=uDUfZyNXFX0