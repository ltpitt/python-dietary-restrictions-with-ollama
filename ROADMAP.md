# ROADMAP

## 0. Target Use Case

**Paste a recipe (or URL) and instantly learn whether it violates my saved dietary restrictions (allergens, diet style), with clear, source‑linked explanations and safe alternatives.**

---

## 1. Frictionless Onboarding & First-Run Experience (MVP)
- **Goal:** A first‑time user succeeds in <60 seconds, without reading docs.
- One-screen, guided setup: Choose from common presets (vegan, vegetarian, halal, kosher, low‑FODMAP, nut‑free) + Top allergen toggles. Recognition over recall; error prevention.
- Explain that the model runs locally via Ollama and show status (“Model downloaded… ready”).
- Two input paths:
  - Paste recipe text (fastest path).
  - Paste a URL (auto‑fetch, then show the captured ingredient list for verification). If fetcher not ready, use a labeled textarea with example placeholder.
- One big, obvious primary action: “Check my recipe.”
- Show immediate feedback (spinner + “Analyzing… ~6s”), and allow Cancel.

---

## 2. Opinionated, Structured Output (No “LLM Blob”)
- **Goal:** Replace free‑form text with consistent, scannable sections.
- Pass/Fail summary (traffic‑light iconography).
- Violations list (ingredient → violated rule → severity → why).
- Safer alternatives (actionable substitutions).
- Confidence & limitations (model info, caveats).
- **Tip:** Use a JSON “contract” internally and render UI from it.

---

## 3. Build-in Trust & Explainability
- **Goal:** Help users understand why something failed and what to do next.
- Explain “why it violates” in plain language.
- Cite rule source (preset vs. user‑defined), link to allergen reference (FDA, etc.).
- Show model/system status and timestamp the check.

---

## 4. Presets + Personalization
- **Goal:** Recognition over recall; speed for experts.
- Diet templates (vegan, vegetarian, halal, kosher).
- Allergen switches (Top 9 by region) + custom ingredients.
- Profiles (“Me”, “Partner”, “Child”) and quick switch.

---

## 5. Robust Ingredient Recognition
- **Goal:** Minimize false negatives/positives from phrasing variations.
- Normalize ingredient text (lowercase, lemmatize, split quantities).
- Maintain a synonym map (e.g., tahini ↔ sesame).
- (Later) NER fallback with the model for unknowns, but deterministic list first.

---

## 6. Tight Feedback Loop: Corrections & “Teach the App”
- **Goal:** Let users fix errors immediately and improve future checks.
- “This looks wrong” → mark/correct → app updates synonym map and re‑checks.
- Thumbs up/down on each violation explanation.

---

## 7. Performance & Local Model Hygiene
- **Goal:** Users feel the app is responsive even on modest hardware.
- Warm the model (lazy‑load at startup).
- Stream partial results (summary first, then details).
- Provide clear model instructions and status checks.

---

## 8. Accessibility & Inclusive UX (WCAG 2.2 AA)
- **Goal:** Everyone can complete the core task.
- Clear labels, error messages tied to fields, keyboard-friendly controls, visible focus, color contrast.
- Multi‑step flows require focus management and back navigation.
- Use a lightweight WCAG checklist while building forms.

---

## 9. Safety Rails & Tone
- **Goal:** Reduce harm and set the right expectations for health contexts.
- Clarify not a substitute for medical advice; encourage label reading.
- Default to conservative flags; allow strictness adjustment.

---

## 10. Import Paths That Match Real Life
- **Goal:** Reduce friction of getting recipes into the checker.
- Paste URL → extract recipe (show extracted text for confirmation).
- Copy/paste ingredients (works everywhere).
- (Later) Photo of label → OCR for packaged foods; start with manual paste.

---

## 11. Batch Checks & Shareable Reports
- **Goal:** Leverage for weekly meal prep or family planning.
- Check multiple recipes and export shareable summary (PDF/Markdown).
- Local history with search.

---

## 12. Minimal Observability (Privacy‑First)
- **Goal:** Help improve the product without invading privacy.
- Local event log (anonymized counts: checks run, duration, top unknowns).
- Telemetry opt-in only, with clear disclosure.

---

## Suggested Delivery Plan (Quick Wins → Durable Value)

### v0.2 (1–2 days)
- Single‑screen UX (textarea + diet/allergen toggles + “Check”).
- Deterministic Top 9 allergens rules file + simple synonym map.
- Structured JSON output → rendered “Summary / Violations / Alternatives.”
- Basic status/loader/cancel and error messages.
- Save one profile locally.
- (Use the ollama-python client and JSON output mode.)

### v0.3 (next week)
- Presets & multiple profiles.
- Corrections (“mark as safe/flag”) that update the synonym map.
- History of checks (local only).
- Accessibility pass on forms (labels, errors, focus).

### v0.4 (weeks 2–3)
- URL importer with visible extracted text.
- Batch check (upload .txt/.md with multiple recipes; or paste many).
- Export shareable report.

### v0.5 (1–2 months)
- Optional OCR for labels (if you want packaged food flow).
- Region‑aware allergen presets (US/EU differences), and richer references.

---

## Implementation Notes for PoC
- System prompt should enforce JSON schema (e.g., “Respond only as valid JSON with fields X/Y/Z”).
- Wrap model calls in a timeout + retry; show user‑friendly error if Ollama isn’t running, plus 1‑click copy of the command to start it.
- Keep rules engine outside the model: deterministic first, LLM for edge cases/explanations.
- Add a tiny test suite with canned inputs.
- Document hardware expectations (“First run downloads ~X GB; typical checks ~2–8s on 16GB RAM”).

---

## Why This Order?
This roadmap follows foundational UX principles—make it obvious, fast, and reliable before adding breadth. It mirrors Nielsen’s heuristics (visibility, match to real world, recognition over recall, error prevention, help/recovery) and WCAG basics for forms, which remain the shortest path to a product users actually adopt.

---

## Quick Questions for Tailoring
- Who’s your primary audience right now—allergy sufferers, diet‑style users (vegan/kosher/etc.), or dietitians screening plans?
- Are you aiming for CLI + simple web UI, or CLI‑only for now?
- Do you want to focus on US allergen guidance first or make it region‑aware from day one?

---

*If you’d like, I can draft the v0.2 UI wireframe and the JSON schema + prompt for the structured output next.*
