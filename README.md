# CalmText

A Streamlit app that rewrites overwhelming text into calmer, more accessible language — entirely on your own machine.

## Overview

CalmText takes text you paste in — legal documents, medical information, emails, anything overwhelming — and rewrites it into clearer, more accessible language. The rewriting is done by a locally-running AI model through [Ollama](https://ollama.com), so the text never leaves your machine.

You choose how the text should be rewritten from five accessibility-focused modes, then compare the original and the rewritten version side by side.

## Why this project?

Dense, overwhelming text is a real barrier for many readers, including people with ADHD or dyslexia, or anyone dealing with a stressful legal or medical document. Sending that kind of sensitive text to a cloud AI service isn't always appealing either. CalmText addresses both: accessible rewriting, powered entirely by a model running locally.

## Features

- **Five accessibility modes** — Simplify, ADHD-friendly, Dyslexia-friendly, Calm tone, and Bullet summary.
- **Runs fully locally** — powered by a local Ollama model, with no cloud calls and no usage limits.
- **Side-by-side comparison** — the original and rewritten text are shown next to each other.
- **Privacy by design** — pasted text is only used for the transformation and is never stored.
- **Works offline after setup** — once the Ollama model is downloaded, the app runs entirely on your machine.

## Demo

A short screen recording shows CalmText running locally: pasting sample text, selecting a mode, and comparing the original against the rewritten result.

[Watch the demo](docs/demo.mp4)

## How it works

1. Paste text into the input box.
2. Choose one of the five reading-support modes.
3. Click **Transform Text**.
4. The app sends the text, along with mode-specific rewriting instructions, to a local Ollama model.
5. The rewritten result is displayed next to the original for comparison.

Every mode shares the same core rules: preserve all meaning, never invent facts, keep the same language, and avoid commentary or added titles. Bullet points are used only in Bullet summary mode, and formatting uses accessibility-focused conventions, such as scannable structure and proper bullet characters.

## Design notes

**Known limitation:** like the rewriting rules themselves, meaning-preservation is enforced entirely by the prompt, not verified in code. Nothing checks that the rewritten version actually preserved the original's meaning or didn't drop something important — reliability depends on the local model following instructions, the same way it does in most direct prompt-to-output tools without a separate verification step.

## Tech Stack

Python · Streamlit · [Ollama](https://ollama.com) (local LLM runtime, model: `gemma3:4b`)

## Installation

```bash
# 1. Install Ollama first: https://ollama.com/download

# 2. Then pull the model used by the app
ollama pull gemma3:4b

# 3. Install Python dependencies
pip install streamlit ollama
```

## Usage

```bash
streamlit run calmtext/app.py
```

Open the local URL Streamlit prints (usually `http://localhost:8501`), paste text, choose a mode, and click **Transform Text**.

## Project Structure

| File | Purpose |
|---|---|
| `calmtext/app.py` | The Streamlit application — UI, accessibility modes, and the prompt sent to the local model |
