# Film LLM Wiki

A portfolio demo for a movie-focused **LLM Wiki**: a continuously updated knowledge system with **structured entries**, **grounded Q&A**, and **incremental updates**.

## Why this project exists

Most AI demos stop at a chatbot. This project is positioned differently:

- it treats knowledge as a **living system**
- it keeps content in **structured wiki entries**
- it supports **incremental updates** instead of full rebuilds
- it answers questions with **grounded references**

This is the kind of framing I would use for client work around:
- LLM Wiki / knowledge systems
- AI agents and workflow automation
- continuously updated domain knowledge products

## Demo highlights

### 1. Structured film entries
Each movie is stored as a structured entry rather than a blob of text.

Current sample films:
- Inception
- Blade Runner 2049
- Parasite

### 2. Grounded Q&A
The app answers questions using the loaded entries and returns supporting entries and sources.

### 3. Incremental update flow
New notes can be applied to an existing entry without rebuilding the whole system.

### 4. Portfolio-friendly framing
This demo is intentionally designed to show a client-facing capability:

> Build an LLM Wiki system that organizes domain knowledge into structured entries, supports incremental updates, and answers grounded questions with source references.

## What the web demo shows

The Streamlit app includes:
- a film selector
- a structured JSON-like wiki entry view
- a grounded Q&A box
- an incremental update workflow
- a concise project pitch block

## Project structure

```text
film-llm-wiki/
  app/
    main.py            # CLI demo entry
    models.py          # data models / schema
    qa.py              # grounded Q&A logic
    updater.py         # incremental update logic
    wiki_builder.py    # bootstrap + entry loading
  data/
    raw/               # raw notes
    entries/           # structured wiki entries
  app_streamlit.py     # web demo
  README.md
  PORTFOLIO_COPY.md
```

## Quick start

### CLI version

```bash
cd /home/xqli/.hermes/hermes-agent/film-llm-wiki
python -m app.main
```

### Web version

```bash
cd /home/xqli/.hermes/hermes-agent/film-llm-wiki
streamlit run app_streamlit.py --server.address 0.0.0.0 --server.port 8501 --server.headless true
```

Open:
- `http://127.0.0.1:8501`
- or your Tailscale / LAN address with port `8501`

If Streamlit is missing:

```bash
python -m pip install streamlit
```

## Example use cases

This same pattern can be adapted from films to:
- research knowledge bases
- policy / compliance knowledge systems
- internal company docs
- product knowledge hubs
- media / content archives

## Tech direction for next upgrade

The highest-value next step is:
- connect a real LLM API for entry generation and update suggestions

After that:
- better UI styling
- richer citations
- more source types
- entity links across films, directors, themes, and motifs

## Portfolio positioning

### One-line pitch
**Film LLM Wiki is a practical AI demo that shows how an LLM Wiki can organize evolving knowledge, support grounded question answering, and handle incremental updates.**

### Short client-facing description
I built this project to demonstrate a more useful alternative to static chatbot demos: an LLM Wiki that stores structured knowledge, updates entries incrementally, and keeps answers tied to supporting sources.

### What it signals
- strong LLM product framing
- understanding of structured knowledge design
- awareness of incremental update workflows
- ability to turn technical ideas into demoable products

## Suggested screenshots to add

For a stronger portfolio page, capture:
1. the main Film Entry screen
2. a grounded Q&A response
3. an incremental update result
4. the 3-film selector and JSON entry view

## License

Demo / portfolio project.
