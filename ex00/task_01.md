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
