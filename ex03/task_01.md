# 42 Peer-Eval Defense Coach

## Task Name
42 Peer-Eval Defense Coach

## Context
Every few days at 42 Irbid, I finish a project and book a 15-minute peer evaluation where I need to explain my code and design choices clearly without reading from notes. Turning my rough project notes into concise talking points and likely evaluator questions takes repetitive prep before every defense.

## Input
The project name and a short summary of what I built (files, main concepts, prompts, or key design decisions).

## Expected Output
A plain-text prep sheet under 180 words containing:
1. A 2-sentence elevator pitch I can say out loud when the evaluation starts.
2. 3 key concepts to highlight (one short line each).
3. 3 likely evaluator questions, each paired with a 1-sentence answer hint.

Tone: clear, confident, and conversational—easy to speak aloud during an in-person evaluation.

## Constraints
- Never invent files, features, or libraries that are not mentioned in the input.
- If a detail is missing from the input, stay high-level instead of guessing.
- Keep every line easy to read and speak naturally; no corporate buzzwords.
- Plain text only (no Markdown symbols such as #, **, or backticks).
- Stay under 180 words total.

## Example
**Input:**
Project: Agentic 3x0 — Feed the Machine
Summary: Built outreach.py to read 3 client profiles from clients.txt via {client_profile}, enforce a strict never-invent rule, and generate two HTML sections side by side (original emails and updated emails that handle outdated CRM notes naturally).

**Ideal output:**
Elevator Pitch:
In Agentic 3x0, I built an automated sales outreach script that reads real client profiles from clients.txt and generates personalized emails without inventing facts. It displays both the original emails and a second version that politely handles outdated CRM data side by side in index.html.

Key Concepts to Highlight:
- Grounding: feeding real profile data through {client_profile} stops generic spam-like output.
- Anti-hallucination rule: explicit system prompt rules stop the model from making up stats or past decisions.
- Side-by-side HTML generation: two placeholders and two generate_html calls let reviewers compare both versions directly.

Likely Evaluator Questions:
1. Why use clients.txt instead of pasting profiles into the prompt? Answer hint: Separating data from instructions makes one prompt template reusable across any number of prospects.
2. How did you handle Client 3 with unknown fields? Answer hint: I told the model to greet politely and acknowledge missing details naturally rather than guessing.
3. Why avoid disclaimer phrasing for outdated data? Answer hint: A light check-in sounds like a thoughtful human rep, whereas a disclaimer feels robotic.

---

## Tool 01

**Prompt used to generate tool_01.py:**
```text
Based on tool_template.py and my task_01.md specification ("42 Peer-Eval Defense Coach"), write a complete Python script named tool_01.py using only the Python standard library and the Groq API (llama-3.3-70b-versatile, temperature 0.4, max_tokens 500).
- Load GROQ_API_KEY from .env in the script folder, its parent folder, or its grandparent folder.
- Ask the user for two inputs in the terminal: the project name and a brief summary of what they built (files, concepts, or key decisions). Stop with a helpful message if either input is empty.
- Use a SYSTEM_PROMPT enforcing plain text only (no Markdown # or **), max 180 words, no invented features, with exact sections: Elevator Pitch (2 sentences), Key Concepts to Highlight (3 short bullets), and Likely Evaluator Questions (3 questions with 1-sentence answer hints).
- Print the result in the terminal and inject it safely (escaping HTML and preserving markers with a lambda regex replacement) between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END --> inside dashboard/index.html (resolved relative to SCRIPT_DIR, falling back to ../ex03/dashboard/index.html when run from ex01/).
```

**What you had to fix and how many iterations it took:**
It took 2 iterations to get everything clean and reliable. On the first version, running `tool_01.py` from `ex01/` failed because `dashboard/index.html` is relative to `ex03/`, and any raw `<` or backslash inside model output could break HTML rendering or `re.sub`. In iteration 2, I resolved the dashboard path relative to `SCRIPT_DIR` (with a fallback to `../ex03/dashboard/index.html`), added `html.escape()` plus a `lambda` replacement inside `re.sub()`, and enforced plain-text output with no Markdown symbols.

**Why this tool is useful for you specifically (2 sentences):**
I have to defend almost every project in person at 42 Irbid, and cramming notes right before a 15-minute evaluation always takes longer than expected. This tool turns a two-line summary of what I actually built into a clear pitch and practice questions that match my real code without inventing anything I didn't write.

---

## Dashboard

**Prompt used to generate the dashboard design:**
```text
Generate a clean, responsive dashboard/index.html and dashboard/style.css for my personal AI toolkit at 42 Irbid.
- Header: dark navy background (#0f172a) with emerald accent (#10b981), displaying my name "Mohammad Khair Jaradat", the title "Personal AI Toolkit", and the one-sentence tagline "Two focused AI agents that simplify dense technical notes before I code and sharpen my pitch before every 42 peer evaluation."
- Section 1 ("My SKILLS.md Collection"): a clean 3-column responsive grid showing all 6 SKILLS.md files from this week (Journalist 0x0, HR Recruiter 1x0, Communications 2x0, Sales 3x0, 42 Peer-Eval Defense Coach task_01.md, and Tech Concept & Notes Simplifier task_02.md), each with its badge and a clear one-line description.
- Section 2 ("My Tools"): a 2-column responsive grid with two cards (#tool-01 for "42 Peer-Eval Defense Coach" and #tool-02 for "Tech Concept & Notes Simplifier"), each with its tool number, name, short description, and a styled output area containing the exact HTML comment markers <!-- TOOL_01_OUTPUT_START --> / <!-- TOOL_01_OUTPUT_END --> and <!-- TOOL_02_OUTPUT_START --> / <!-- TOOL_02_OUTPUT_END -->.
- Pre-populate both output areas with realistic example outputs matching each tool's specification so the page looks complete immediately, and keep the markers intact so running tool_01.py or tool_02.py replaces them cleanly.
- Use crisp typography, subtle borders, soft slate background (#f8fafc), and clean spacing with mobile responsiveness.
```

**Final reflection (5 to 8 sentences):**
This week I moved from typing simple prompts in a browser to designing structured, reusable AI workflows that solve real tasks in my daily routine at 42 Irbid. Across the five projects, I built a journalist persona, an ATS-friendly HR formatter, a bilingual job-posting generator with an explicit hierarchy rule, a grounded sales outreach script, and finally two personal agents connected to my own dashboard. What surprised me most was how dramatically output quality changes when you treat a `SKILLS.md` file like an engineering specification instead of a casual chat message. I also saw firsthand how small details—like adding a missing-data fallback, forbidding invented facts, or setting a clear priority rule—turn unpredictable text into something dependable enough to plug straight into code. Putting both tools side by side inside one dashboard made the whole concept of an AI agent click for me: it is not a chatbot, it is a system with instructions, real input, an API call, and a concrete action. Going forward, I plan to run Tool 02 whenever I open a dense new AI or ML subject and Tool 01 right before my peer evaluations. Whenever another repetitive task shows up in future projects, I now know I can write a clean spec, generate a small Python script, and wire it into this same toolkit.
