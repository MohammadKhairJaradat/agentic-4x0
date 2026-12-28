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
