cat > README.md <<'EOF'
# devops-starter

Tiny beginner project to learn Docker and basic deployment workflow.

## What it does
- Runs a minimal Flask app that responds on `/` with a friendly message.
- Demonstrates building a Docker image and running it locally.

## Files
- `app.py` — Flask app
- `Dockerfile` — container definition
- `requirements.txt` — Python deps
- `.dockerignore` — files to ignore when building

## Build & Run (local Docker)

Build the image:
```bash
docker build -t devops-starter .
