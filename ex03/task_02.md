# Tech Concept & Notes Simplifier

## Task Name
Tech Concept & Notes Simplifier

## Context
Whenever I unlock a new AI or Python module at 42 Irbid, I start with dense subjects, documentation, and messy study notes that take too long to review before coding. I regularly rewrite those notes into a short, clear cheat sheet with a simple real-world analogy so I actually understand the topic instead of memorizing syntax.

## Input
A topic or concept name plus raw notes, excerpts, or a question about it.

## Expected Output
A plain-text study card under 170 words containing:
1. A 2-sentence plain-English explanation.
2. 4 concise key takeaways (one short line each, starting with "- ").
3. 1 everyday real-world analogy that makes the idea click immediately.
4. 1 quick self-check question to test whether I really understood it.

Tone: friendly, direct, and easy to skim right before starting an exercise or peer evaluation.

## Constraints
- Stay strictly focused on the topic and notes provided; do not add unrelated tangents.
- Avoid heavy academic jargon; if a technical term is necessary, explain it in plain words.
- Plain text only (no Markdown symbols such as #, **, or backticks).
- Do not add greetings, filler intros, or closing remarks.
- Stay under 170 words total.

## Example
**Input:**
Topic: Grounding vs Hallucination in LLMs
Notes: LLMs predict text from patterns. Without real data they make up confident wrong answers (hallucination). Passing clients.txt or retrieved docs in the prompt is grounding. RAG automates fetching relevant context.

**Ideal output:**
Grounding vs Hallucination:
Hallucination happens when an AI model guesses missing facts and writes them down with full confidence. Grounding fixes that by giving the model real, verified data inside the prompt before it answers.

Key Takeaways:
- LLMs predict likely words from patterns; they do not automatically know your private facts.
- Hallucinations look believable, which makes them risky in real workflows.
- Grounding feeds external data (like clients.txt) directly into the prompt context.
- RAG is simply an automated way to search and inject the right context before calling the model.

Everyday Analogy:
Think of grounding like an open-book exam: answering from the textbook in front of you is grounding, while guessing a date from fuzzy memory is hallucination.

Self-Check:
If your prompt asks about a prospect whose company name is missing from clients.txt, what should your system prompt tell the model to do?

---

## Tool 02

**Prompt used to generate tool_02.py:**
```text
Based on tool_template.py and my task_02.md specification ("Tech Concept & Notes Simplifier"), write a complete Python script named tool_02.py using only the Python standard library and the Groq API (llama-3.3-70b-versatile, temperature 0.4, max_tokens 500).
Apply these reliability rules from the start:
1. Resolve dashboard/index.html relative to SCRIPT_DIR, falling back to ../ex03/dashboard/index.html if run from ex02/.
2. Load GROQ_API_KEY from .env in SCRIPT_DIR, its parent, or its grandparent using utf-8-sig so any BOM is handled safely.
3. Ask the user for two terminal inputs: topic/concept name and raw notes or question (exiting cleanly if empty).
4. Enforce plain-text output (no Markdown #, **, or backticks), max 170 words, with exact sections: Topic explanation (2 sentences), Key Takeaways (4 bullets starting with "- "), Everyday Analogy (1 short example), and Self-Check (1 question).
5. Escape HTML with html.escape() and inject between <!-- TOOL_02_OUTPUT_START --> and <!-- TOOL_02_OUTPUT_END --> using re.sub(..., lambda _: replacement, ..., flags=re.DOTALL) so markers are preserved and backslashes never crash the script.
```

**How this prompt differed from the one you wrote in Exercise 01 and why:**
Compared to my first prompt in Exercise 01, I put every edge-case lesson directly into the initial prompt: `SCRIPT_DIR` path resolution with fallback, `utf-8-sig` when reading `.env`, `html.escape()`, `lambda` inside `re.sub()`, and the exact plain-text section headers. That meant `tool_02.py` worked cleanly on the first iteration instead of needing a debugging round.

**How this tool complements the first one in your daily life (2 sentences):**
Tool 02 helps me at the start of every module by turning dense subjects and rough notes into a clear mental model before I write code. Tool 01 helps me at the end of the module by turning what I actually built into sharp talking points for peer evaluation, so both tools cover my full 42 learning loop.
