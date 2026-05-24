# 🤖 CrewAI Demo — AI Agent Automation

An **AI agent** powered by [CrewAI](https://crewai.com) and **Google Gemini** that autonomously runs a browser automation task using a custom-built Playwright tool.

## What It Does

- Spins up a CrewAI agent with a Gemini LLM backend
- The agent is given a goal: export campaign data from a web portal
- It autonomously decides to use the `crewai-playwright-export` tool
- The tool runs Playwright automation and returns results back to the agent

## Architecture

```
CrewAI Agent (Gemini LLM)
       │
       ▼
  PlaywrightExportTool  ←── Published on PyPI
       │
       ▼
  Playwright Browser
       │
       ▼
  CSV Export
```

## Files

| File | Description |
|---|---|
| `run_crew.py` | Main CrewAI agent script |
| `requirements.txt` | Python dependencies |

## Setup

```bash
pip install -r requirements.txt
```

## Usage

```bash
python run_crew.py
```

## Environment Variables

Create a `.env` file (never commit this!):

```
GEMINI_API_KEY=your_gemini_api_key
PORTAL_USERNAME=your_username
PORTAL_PASSWORD=your_password
```

## Tech Stack

- [CrewAI](https://crewai.com)
- [Google Gemini API](https://ai.google.dev/)
- [Playwright for Python](https://playwright.dev/python/)
- [crewai-playwright-export](https://pypi.org/project/crewai-playwright-export/) (PyPI)
