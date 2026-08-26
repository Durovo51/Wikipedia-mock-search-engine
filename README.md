# WikiSearch

A Wikipedia search engine clone that ranks results using BM25, implemented from scratch rather than pulled in from a library. It parses raw Wikipedia XML dumps into a searchable index and serves queries through a Streamlit front end.

[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![NLTK](https://img.shields.io/badge/NLTK-3776AB?style=for-the-badge)](https://www.nltk.org/)

**Live app:** https://durovo-wikisearch.streamlit.app/

---

## About

I built this to understand how search engines actually rank results instead of just calling a library and trusting the output. The whole scoring pipeline, term frequency, inverse document frequency, and length normalization, is hand-written. Wikipedia dumps get parsed and cleaned, then queries get scored against that corpus and returned ranked by relevance.

## Features

- BM25 scoring written from scratch, no ranking library
- Parses Wikipedia XML dumps with `mwxml` and strips markup with `mwparserfromhell`
- NLTK for tokenizing and cleaning text before indexing
- Corpus and index managed with pandas
- Simple Streamlit UI for running queries

## Tech Stack

| Component | Library |
|---|---|
| Web interface | Streamlit |
| Data handling | pandas |
| Text preprocessing | NLTK |
| XML dump parsing | mwxml |
| Wikitext cleaning | mwparserfromhell |
| Ranking | Custom BM25 |


## License

MIT
