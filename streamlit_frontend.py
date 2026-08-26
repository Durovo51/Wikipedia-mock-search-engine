import streamlit as st
import sqlite3
import pandas as pd
import searching
import time

@st.cache_resource
def get_db_connection():
    return sqlite3.connect("wiki_corpus.db", check_same_thread=False)

conn = get_db_connection()

st.title("BM25 Search Engine Demo")
st.markdown(
    '<p style="font-size: 20px;">Search through the indexed document corpus</p>',
    unsafe_allow_html=True,
)

search_query = st.text_input("Enter a keyword:")
naive_search = st.checkbox("Naive substring search comparison")

def get_bm25_results(query):
    results = searching.search(query)
    rows = []
    for doc_id, score in results:
        row = conn.execute(
            "SELECT title, text FROM documents WHERE doc_id = ?", (doc_id,)
        ).fetchone()
        if row:
            title, text = row
            rows.append({"doc_id": doc_id, "score": round(score, 3), "title": title, "text": text[:200]})
    return pd.DataFrame(rows)

def get_naive_results(query):
    t0_naive = time.perf_counter()
    sql = """
        SELECT doc_id, title, text 
        FROM documents 
        WHERE title LIKE ? OR text LIKE ?
        LIMIT 10
    """
    pattern = f"%{query}%"
    valueToReturn = pd.read_sql_query(sql, conn, params=(pattern, pattern)) #Like this to acurately measure run time
    t1_naive = time.perf_counter()
    naive_ms = (t1_naive - t0_naive) * 1000
    print(f"Naive Search took {naive_ms:.2f} ms")
    return valueToReturn


if search_query:
    bm25_df = get_bm25_results(search_query)

    if naive_search:
        col1_BM25, col2_naive = st.columns([1, 1])

        with col1_BM25:
            st.markdown("### BM25 Ranked Search")
            if not bm25_df.empty:
                st.dataframe(bm25_df, use_container_width=True)
            else:
                st.warning("No matching documents found.")

        with col2_naive:
            st.markdown("### Naive Substring Search")
            naive_df = get_naive_results(search_query)
            if not naive_df.empty:
                st.dataframe(naive_df, use_container_width=True)
            else:
                st.warning("No matching documents found.")

    else:
        st.success(f"Top results for {search_query}:")
        if not bm25_df.empty:
            st.dataframe(bm25_df, use_container_width=True)
        else:
            st.warning("No matching documents found in the corpus.")

col1_text, col2_text = st.columns(2)

if naive_search:
    with col1_text:
        st.markdown(
            "BM25 is the industry standard for search. It tokenizes queries and mathematically scores words based on their frequency, their rarity, and the document's length to return the most relevant results."
        )
    with col2_text:
        st.markdown(
            "Naive search scans for exact text matches without weighting words. Because it ignores word rarity and document length, it often returns irrelevant documents simply because they repeat a common word. It also runs linearly, making it much slower than BM25's inverted index."
        )


col1_button, col2_button, col3_button = st.columns([1, 1, 1])

with col1_button:
    st.link_button(
        "Link to GitHub Repository",
        "https://github.com/Durovo51/Wikipedia-mock-search-engine",
        use_container_width=True
    )
with col2_button:
    st.link_button(
        "Link to LinkedIn",
        "https://www.linkedin.com/in/jake-bryant-079484330/",
        use_container_width=True
        
    )
with col3_button:
    st.link_button(
        "Link to Youtube Demonstration",
        "https://www.youtube.com/@Dev-Durovo",
        use_container_width=True
    )
    
