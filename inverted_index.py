import sqlite3
import tokenize_and_stem_pipeline
import pickle

def build_index():
    conn = sqlite3.connect("wiki_corpus.db")
    words_dict = {}
    doc_lengths = {}



    for row in conn.execute("SELECT doc_id, title, text FROM documents"):
        doc_id, title, text = row
        print(doc_id, title)
        tokens = tokenize_and_stem_pipeline.tokenize_text(text)
        doc_lengths[doc_id] = len(tokens) 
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
    return words_dict, doc_lengths     
    
    
if __name__ == "__main__":
    words_dict, doc_lengths = build_index()     # <-- unpack both

    with open("inverted_index.pkl", "wb") as f:
        pickle.dump(words_dict, f)

    with open("doc_lengths.pkl", "wb") as f:
        pickle.dump(doc_lengths, f)

    print(f"Index built with {len(words_dict)} unique terms across {len(doc_lengths)} documents.")