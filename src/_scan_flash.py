from pathlib import Path
lines = Path("app.py").read_text(encoding="utf-8", errors="ignore").splitlines()
for i, l in enumerate(lines, 1):
    low = l.lower()
    if any(k in low for k in ("login_message", "flash(", "unauthorized", "before_request")):
        print(f"app.py:{i}: {l.strip()}")
