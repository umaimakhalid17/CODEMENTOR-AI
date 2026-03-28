# 🤖 CodeMentor-AI

An AI-powered code review and generation tool built with **FastAPI** and **Claude** (Anthropic). Submit your code for instant structured feedback, or describe what you want and get production-ready code generated on demand.

---

## ✨ Features

- **Code Review** — Get detailed, structured analysis including a quality score, issues by severity, improvement suggestions, positives, and an optional refactored version.
- **Code Generation** — Describe a task in plain English and receive complete, explained code in any language.
- **Auto Language Detection** — No need to specify the language for reviews; the AI figures it out.
- **Structured JSON Responses** — All API responses are clean, predictable JSON — easy to parse and integrate.
- **REST API** — Fully documented FastAPI backend with interactive Swagger docs out of the box.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.9+
- An [Anthropic API key](https://console.anthropic.com/)

### Installation

```bash
# Clone the repository
git clone https://github.com/your-username/codementor-ai.git
cd codementor-ai

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn anthropic python-dotenv
```

### Configuration

Set your Anthropic API key as an environment variable:

```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

Or create a `.env` file in the project root:

```
ANTHROPIC_API_KEY=your_api_key_here
```

### Running the Server

```bash
python main.py
```

The server starts at `http://localhost:8000`. Visit `http://localhost:8000/docs` for the interactive API documentation.

---

## 📡 API Reference

### `POST /api/review`

Review existing code and receive structured feedback.

**Request Body:**
```json
{
  "code": "def add(a, b):\n    return a + b",
  "language": "Python"
}
```

> `language` defaults to `"auto-detect"` if omitted.

**Response:**
```json
{
  "summary": "Simple, functional addition utility.",
  "score": 7,
  "issues": [
    {
      "severity": "low",
      "title": "Missing type hints",
      "description": "Adding type annotations improves readability and tooling support.",
      "line": "1"
    }
  ],
  "improvements": [
    {
      "title": "Add type hints",
      "description": "Annotate function parameters and return type.",
      "example": "def add(a: int, b: int) -> int:"
    }
  ],
  "positives": ["Clean and readable", "Does one thing well"],
  "refactored": "def add(a: int, b: int) -> int:\n    return a + b"
}
```

---

### `POST /api/generate`

Generate code from a natural language prompt.

**Request Body:**
```json
{
  "prompt": "A function that reads a CSV file and returns a list of dictionaries",
  "language": "Python"
}
```

> `language` defaults to `"Python"` if omitted.

**Response:**
```json
{
  "code": "import csv\n\ndef read_csv(filepath: str) -> list[dict]:\n    ...",
  "language": "Python",
  "explanation": "Step-by-step breakdown of how the code works...",
  "usage": "Call read_csv('data.csv') to get a list of row dictionaries.",
  "dependencies": ["csv (built-in)"]
}
```

---

### `GET /api/health`

Check service status.

```json
{ "status": "ok", "service": "CodeMentor-AI" }
```

---

## 🗂️ Project Structure

```
codementor-ai/
├── main.py              # FastAPI app, routes, and AI prompts
├── static/              # Static assets (CSS, JS, images)
├── templates/
│   └── index.html       # Frontend UI
└── README.md
```

---

## 🛠️ Tech Stack

| Layer     | Technology                          |
|-----------|-------------------------------------|
| Backend   | [FastAPI](https://fastapi.tiangolo.com/) |
| AI Model  | [Claude (Anthropic)](https://www.anthropic.com/) — `claude-sonnet-4` |
| Server    | [Uvicorn](https://www.uvicorn.org/) |
| Validation| [Pydantic](https://docs.pydantic.dev/) |

---

## 🔒 Security Notes

- Never commit your `ANTHROPIC_API_KEY` to version control. Use environment variables or a secrets manager.
- The CORS middleware is currently set to allow all origins (`*`). Restrict this in production to your specific frontend domain.

---

## 🤝 Contributing

Contributions are welcome! Please open an issue to discuss your idea before submitting a pull request.

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m 'Add your feature'`
4. Push and open a Pull Request

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
