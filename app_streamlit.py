from __future__ import annotations

import json

try:
    import streamlit as st
except ImportError:  # pragma: no cover
    raise SystemExit(
        "Streamlit is not installed. Install it with `python -m pip install streamlit`, then run `streamlit run app_streamlit.py`."
    )

from app.qa import answer_question
from app.updater import incremental_update
from app.wiki_builder import bootstrap_sample_data, load_entries


bootstrap_sample_data()
entries = load_entries()
entry_map = {entry.title: entry for entry in entries}

st.set_page_config(page_title="Film LLM Wiki", layout="wide")
st.title("🎬 Film LLM Wiki")
st.caption("A minimal movie-focused LLM Wiki demo with structured entries, grounded Q&A, and incremental updates.")

left, right = st.columns([1, 1])

with left:
    st.subheader("Film Entry")
    selected_title = st.selectbox("Choose a film", list(entry_map.keys()))
    selected_entry = entry_map[selected_title]
    st.json(selected_entry.model_dump(), expanded=False)

with right:
    st.subheader("Grounded Q&A")
    question = st.text_input("Ask a question", value=f"What are the key themes of {selected_title}?")
    if st.button("Answer question"):
        result = answer_question(question, entries)
        st.markdown("### Answer")
        st.write(result.answer)
        st.markdown("### Supporting entries")
        st.write(result.supporting_entries)
        st.markdown("### Supporting sources")
        st.write(result.supporting_sources)

st.divider()
st.subheader("Incremental update")
source_title = st.text_input("New source title", value="New thematic note")
source_summary = st.text_area(
    "New source summary",
    value="This note argues that Inception links memory, identity, and surveillance through dream control.",
    height=120,
)
if st.button("Apply update"):
    updated = incremental_update(selected_entry.slug, source_title, source_summary)
    st.success("Entry updated")
    st.json(updated.model_dump(), expanded=False)

st.divider()
st.subheader("Project pitch")
st.code(
    "Built an LLM Wiki system that organizes film knowledge into structured entries, "
    "supports incremental updates, and answers grounded questions with source references."
)
