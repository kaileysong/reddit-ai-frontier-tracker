# Reddit AI Frontier Tracker

A small, personal, non-commercial, read-only tool for following AI research,
models, agents, generative media, hardware, and deployment discussions on
Reddit. It retrieves recent public submissions, classifies frontier topics, and
produces Markdown and JSON reports that link back to the original threads.

The initial community list is:

- `r/MachineLearning`
- `r/LocalLLaMA`
- `r/artificial`
- `r/singularity`
- `r/OpenAI`
- `r/ClaudeAI`
- `r/StableDiffusion`
- `r/comfyui`
- `r/Ollama`
- `r/LocalAI`

## Scope and data handling

- Read-only: the tool does not post, vote, message, moderate, or modify Reddit.
- Personal and non-commercial: reports are intended for a single local user.
- No AI training, user profiling, advertising, or bulk data export.
- No Reddit usernames or profile data are stored.
- The cache is replaced on successful refresh and automatically expires after
  48 hours. Reports include links to the original Reddit discussions.
- API rate-limit response headers are logged by PRAW/Reddit as applicable; the
  default run retrieves at most 50 recent submissions.

Use of this project remains subject to Reddit's Developer Terms, Data API Terms,
Responsible Builder Policy, community rules, and API approval requirements.

## Setup

Reddit Data API approval and an OAuth application are required. After approval,
copy `.env.example` to `.env` or set these environment variables directly:

```text
REDDIT_CLIENT_ID=...
REDDIT_CLIENT_SECRET=...
REDDIT_USER_AGENT=windows:reddit-ai-frontier-tracker:v0.1.0 (by /u/your_username)
```

Install in a virtual environment:

```powershell
py -3 -m venv .venv
.venv\Scripts\python -m pip install -e .
```

PowerShell example:

```powershell
$env:REDDIT_CLIENT_ID = "your-client-id"
$env:REDDIT_CLIENT_SECRET = "your-client-secret"
$env:REDDIT_USER_AGENT = "windows:reddit-ai-frontier-tracker:v0.1.0 (by /u/your_username)"
.venv\Scripts\ai-frontier-tracker.exe --limit 50 --output output
```

The command writes `output/latest.md`, `output/latest.json`, and a short-lived
cache file. Override the community list with `--subreddits`, for example:

```powershell
.venv\Scripts\ai-frontier-tracker.exe --subreddits MachineLearning LocalLLaMA OpenAI --limit 25
```

## Development

```powershell
.venv\Scripts\python -m pip install -e ".[dev]"
.venv\Scripts\python -m pytest
```
