import sqlite3
import tokenize_and_stem_pipeline


conn = sqlite3.connect("wiki_corpus.db")
words_dict = {}



for row in conn.execute("SELECT doc_id, title, text FROM documents"):
    doc_id, title, text = row
    print(doc_id, title)
    tokens = tokenize_and_stem_pipeline.tokenize_text(text)
    print(doc_id, title, tokens[:10])
    
    for token in tokens:
        if token not in words_dict:
        #word is brand new so set it's count to one
            words_dict[token] = {doc_id: 1}
    else:
        #word exists but is it in the document yet?
        if doc_id not in words_dict[token]:
            words_dict[token][doc_id] = 1
        else:
            words_dict[token][doc_id] += 1
                
conn.close()