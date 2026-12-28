"""
tool_01.py
----------
42 Peer-Eval Defense Coach — Agentic 4x0 (Make It Yours)

Turns a project name and short summary of what you built into a concise
peer-evaluation prep sheet: elevator pitch, key concepts, and likely Q&A.
Prints the result and injects it into dashboard/index.html.

Usage:
    python3 tool_01.py
"""

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL     = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL   = "llama-3.3-70b-versatile"
TEMPERATURE  = 0.4
MAX_TOKENS   = 500

SCRIPT_DIR   = os.path.dirname(os.path.abspath(__file__))
TOOL_SECTION = "TOOL_01_OUTPUT"


def resolve_dashboard_path() -> str:
    """Find dashboard/index.html whether run from ex03/ or ex01/."""
    local_path = os.path.join(SCRIPT_DIR, "dashboard", "index.html")
    if os.path.exists(local_path):
        return local_path
    return os.path.join(os.path.dirname(SCRIPT_DIR), "ex03", "dashboard", "index.html")


HTML_OUTPUT_FILE = resolve_dashboard_path()


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    parent_dir = os.path.dirname(SCRIPT_DIR)
    grandparent_dir = os.path.dirname(parent_dir)
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
        os.path.join(parent_dir, ".env"),
        os.path.join(grandparent_dir, ".env"),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Create a .env file with GROQ_API_KEY=your_key_here in ex03/ or agent4/.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print("  Sending your project notes to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read().decode("utf-8")
        if status == 401:
            print("\n  [ERROR] Authentication failed (HTTP 401). Check your GROQ_API_KEY.\n")
        elif status == 429:
            print("\n  [ERROR] Rate limit hit (HTTP 429). Wait 60 seconds and try again.\n")
        else:
            print(f"\n  [ERROR] Unexpected API response (HTTP {status}): {body}\n")
        sys.exit(1)
    except OSError:
        print("\n  [ERROR] Could not connect to api.groq.com. Check your internet connection.\n")
        sys.exit(1)

    print("  Response received.\n")
    return content


# ============================================================
# Inject output into dashboard (re-runnable & HTML-safe)
# ============================================================

def inject_into_dashboard(content: str, html_file: str = HTML_OUTPUT_FILE) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag   = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.exists(html_file):
        print(f"\n  [ERROR] '{html_file}' not found.")
        print("  Make sure ex03/dashboard/index.html exists before injecting.\n")
        sys.exit(1)

    with open(html_file, "r", encoding="utf-8") as f:
        page = f.read()

    if start_tag not in page or end_tag not in page:
        print(f"\n  [ERROR] Markers '{start_tag}' / '{end_tag}' not found in {html_file}.\n")
        sys.exit(1)

    formatted_lines = [
        f"                        <p>{html.escape(line.strip())}</p>"
        for line in content.split("\n")
        if line.strip()
    ]
    formatted = "\n".join(formatted_lines)
    replacement = f"{start_tag}\n{formatted}\n                        {end_tag}"

    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        lambda _: replacement,
        page,
        flags=re.DOTALL,
    )

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(new_html)

    print(f"  Output injected into '{html_file}'.")


# ============================================================
# SYSTEM PROMPT (derived from task_01.md)
# ============================================================

SYSTEM_PROMPT = """
You are a concise, practical 42 Irbid peer-evaluation defense coach.
Turn the student's project name and summary into a clear, speakable prep sheet under 180 words.

Use this exact structure in plain text only (no Markdown symbols like #, **, or backticks):
Elevator Pitch:
[Exactly 2 clear sentences the student can say out loud at the start of the defense.]

Key Concepts to Highlight:
- [Short concept 1 explained in one line]
- [Short concept 2 explained in one line]
- [Short concept 3 explained in one line]

Likely Evaluator Questions:
1. [Question] Answer hint: [1-sentence hint]
2. [Question] Answer hint: [1-sentence hint]
3. [Question] Answer hint: [1-sentence hint]

Rules:
- Never invent files, features, or libraries not mentioned in the input.
- If a detail is missing from the input, stay high-level instead of guessing.
- Keep the tone natural, confident, and conversational—no corporate buzzwords.
- Never add greetings or closing remarks outside the sections above.
"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    print("\n=== 42 Peer-Eval Defense Coach (Tool 01) ===\n")
    project_name = input("Project name: ").strip()
    project_summary = input("Brief summary of what you built: ").strip()

    if not project_name or not project_summary:
        print("\n  [ERROR] Both project name and summary are required.\n")
        sys.exit(1)

    user_prompt = f"""
Prepare a peer-evaluation defense sheet using only the details below.

Project: {project_name}
Summary: {project_summary}
"""

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    print()
    inject_into_dashboard(result)
