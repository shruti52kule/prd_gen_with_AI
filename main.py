from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="AI PRD Generator",
    description="Generate full Product Requirement Documents using Claude AI",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


# ---------- Request / Response Models ----------

class PRDRequest(BaseModel):
    product_idea: str
    target_audience: str
    platform: str = "Web"  # Web, Mobile, Desktop, API
    timeline: str = "3 months"

class PRDResponse(BaseModel):
    title: str
    overview: str
    problem_statement: str
    goals: list[str]
    user_personas: list[dict]
    user_stories: list[str]
    functional_requirements: list[str]
    non_functional_requirements: list[str]
    success_metrics: list[str]
    out_of_scope: list[str]
    timeline: str
    risks: list[str]


# ---------- Prompt Builder ----------

def build_prompt(req: PRDRequest) -> str:
    return f"""
You are a senior product manager at a top tech company. Generate a detailed, structured PRD.

Product Idea: {req.product_idea}
Target Audience: {req.target_audience}
Platform: {req.platform}
Timeline: {req.timeline}

Return ONLY a valid JSON object with these exact keys:
{{
  "title": "string",
  "overview": "string (2-3 sentences)",
  "problem_statement": "string",
  "goals": ["goal1", "goal2", "goal3"],
  "user_personas": [
    {{"name": "string", "role": "string", "pain_point": "string"}}
  ],
  "user_stories": ["As a [user], I want to [action] so that [benefit]", ...],
  "functional_requirements": ["FR1: ...", "FR2: ...", ...],
  "non_functional_requirements": ["NFR1: Performance...", "NFR2: Security...", ...],
  "success_metrics": ["Metric 1", "Metric 2", ...],
  "out_of_scope": ["item1", "item2"],
  "timeline": "string describing phases",
  "risks": ["Risk 1: ...", "Risk 2: ..."]
}}

Be specific, technical, and realistic. No markdown, no explanation — just the JSON.
"""


# ---------- Routes ----------

@app.get("/")
def root():
    return {
        "message": "AI PRD Generator API",
        "docs": "/docs",
        "endpoints": {
            "generate_prd": "POST /generate-prd",
            "health": "GET /health"
        }
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/generate-prd", response_model=PRDResponse)
def generate_prd(request: PRDRequest):
    if not request.product_idea or not request.target_audience:
        raise HTTPException(status_code=400, detail="product_idea and target_audience are required.")

    try:
        message = client.messages.create(
            model="claude-opus-4-5",
            max_tokens=2048,
            messages=[
                {"role": "user", "content": build_prompt(request)}
            ]
        )

        import json
        raw = message.content[0].text.strip()

        # Strip markdown code fences if present
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        raw = raw.strip()

        prd_data = json.loads(raw)
        return PRDResponse(**prd_data)

    except json.JSONDecodeError as e:
        raise HTTPException(status_code=500, detail=f"Failed to parse AI response: {str(e)}")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/generate-prd/markdown")
def generate_prd_markdown(request: PRDRequest):
    """Same as /generate-prd but returns a formatted Markdown string."""
    prd = generate_prd(request)

    md = f"""# {prd.title}

## Overview
{prd.overview}

## Problem Statement
{prd.problem_statement}

## Goals
{chr(10).join(f"- {g}" for g in prd.goals)}

## User Personas
{chr(10).join(f"**{p['name']}** ({p['role']}): {p['pain_point']}" for p in prd.user_personas)}

## User Stories
{chr(10).join(f"- {s}" for s in prd.user_stories)}

## Functional Requirements
{chr(10).join(f"- {r}" for r in prd.functional_requirements)}

## Non-Functional Requirements
{chr(10).join(f"- {r}" for r in prd.non_functional_requirements)}

## Success Metrics
{chr(10).join(f"- {m}" for m in prd.success_metrics)}

## Out of Scope
{chr(10).join(f"- {o}" for o in prd.out_of_scope)}

## Timeline
{prd.timeline}

## Risks
{chr(10).join(f"- {r}" for r in prd.risks)}
"""
    return {"markdown": md}
