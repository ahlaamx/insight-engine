# Insight Engine | Evidence-linked feedback analysis
A local, deterministic NLP prototype for product research. Thirty synthetic feedback records, keyword-based multi-label classification, frequency counts and verbatim evidence IDs. Mentions are not sentiment or unique users. Positive and negative feedback can share a theme. The prototype does not use an LLM, embeddings or external API. No real user research was conducted.

Run `python engine.py` (Python 3.8+), then open `dashboard.html`. The dashboard supports theme selection and text search. Classification and evidence integrity tests are included in the script. Browser interaction is not independently tested.

## Product opportunities
Investigate search relevance and persistent filters; prototype guided onboarding; test performance with measured latency; clarify privacy controls; evaluate reporting and export needs. Validate with real interviews before prioritizing. Counts are synthetic and keyword coverage is limited (e.g. inflections can be missed).

## LinkedIn description
Built a local evidence-linked product feedback analysis prototype using Python and rule-based NLP. Classified synthetic feedback into multiple themes, preserved traceable evidence, and created a browser-based research explorer. Documented limitations and validation tests. Designed as a foundation for future LLM-assisted qualitative research.
