Installation:
- download websocat from https://github.com/vi/websocat/releases 
- download requirements 
    `python install -r "requirements.txt"`

Run FastAPI server:
- Terminal 1: 
    `uvicorn server:app --reload --port 5000`

Test webhooks:
- Terminal 2: 
    `websocat ws://127.0.0.1:5000/tunnel`

- Terminal 3: 
    `curl -X POST http://localhost:5000/webhook \`
        `-H "Content-Type: application/json" \`
        `-H "X-GitHub-Event: push" \`
        `-d '{"ref": "refs/heads/main", "repository": {"name": "test-repo"}}'`
