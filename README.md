# 🧠 AI PRD Generator

> Generate full, structured Product Requirement Documents in seconds using Claude AI + FastAPI.

---

## 🚀 Features

- **One API call** → complete PRD with goals, user stories, requirements, metrics & risks
- **Two output formats**: structured JSON or clean Markdown
- **Interactive Swagger docs** at `/docs`
- Powered by **Anthropic Claude**

---

## 📦 Tech Stack

| Layer | Tool |
|-------|------|
| API Framework | FastAPI |
| AI Model | Claude (Anthropic) |
| Validation | Pydantic v2 |
| Server | Uvicorn |

---

## 🛠️ Setup

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/ai-prd-generator.git
cd ai-prd-generator
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Set up environment variables
```bash
cp .env.example .env
# Open .env and add your Anthropic API key
```

Get your API key from [console.anthropic.com](https://console.anthropic.com)

### 5. Run the server
```bash
uvicorn main:app --reload
```

Visit **http://localhost:8000/docs** for the interactive Swagger UI.

---

## 📡 API Endpoints

### `POST /generate-prd`
Returns a structured JSON PRD.

**Request body:**
```json
{
  "product_idea": "A Slack bot that summarizes long threads",
  "target_audience": "Remote teams and project managers",
  "platform": "Web",
  "timeline": "3 months"
}
```

**Response:**
```json
{
  "title": "SlackSumBot – Thread Summarization Bot",
  "overview": "...",
  "problem_statement": "...",
  "goals": ["...", "..."],
  "user_personas": [{"name": "...", "role": "...", "pain_point": "..."}],
  "user_stories": ["As a PM, I want to..."],
  "functional_requirements": ["FR1: ..."],
  "non_functional_requirements": ["NFR1: ..."],
  "success_metrics": ["..."],
  "out_of_scope": ["..."],
  "timeline": "...",
  "risks": ["..."]
}
```

---

### `POST /generate-prd/markdown`
Returns a formatted Markdown string, ready to paste into Notion, Confluence, or GitHub.

---

### `GET /health`
Returns `{ "status": "ok" }` — useful for deployment health checks.

---

## 🧪 Example curl

```bash
curl -X POST http://localhost:8000/generate-prd \
  -H "Content-Type: application/json" \
  -d '{
    "product_idea": "AI-powered meeting notes summarizer",
    "target_audience": "Product managers and engineering leads",
    "platform": "Web",
    "timeline": "2 months"
  }'
```

---

## 📁 Project Structure

```
ai-prd-generator/
├── main.py              # FastAPI app + all routes
├── requirements.txt     # Python dependencies
├── .env.example         # Environment variable template
├── .gitignore           # Ignores .env and junk files
└── README.md            # This file
```

---

## 🌐 Deploy (Optional)

You can deploy this to **Railway**, **Render**, or **Fly.io** for free:

```bash
# Railway (easiest)
npm install -g @railway/cli
railway login
railway init
railway up
```

Set `ANTHROPIC_API_KEY` as an environment variable in your deployment dashboard.

---

## 📄 License

MIT — free to use and modify.
