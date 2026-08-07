import sqlite3
import tokenize_and_stem_pipeline
import math
import pickle

with open("inverted_index.pkl", "rb") as f:
    words_dict = pickle.load(f)

with open("doc_lengths.pkl", "rb") as f:
    doc_lengths = pickle.load(f)

def document_frequencey(term):
    if term not in words_dict:
        return 0
    return len(words_dict[term])
    

total_documents = len(doc_lengths)
def IDF(term):
    df = document_frequencey(term)
    if df == 0:
        return 0
    IDF_score = math.log(total_documents / df)
    return IDF_score
    
avg_doc_length = sum(doc_lengths.values()) / len(doc_lengths)   
    
def mm25_ranking(search_terms, document, k1 = 1.5, b = 0.75):
    score = 0.0
    if not search_terms:
        return 0.0
    doc_length = doc_lengths.get(document, 0)
    for term in search_terms:
        if term in words_dict and document in words_dict[term]:
            term_frequency = words_dict[term][document]
            idf = IDF(term)
            numerator = term_frequency * (k1 + 1)
            denominator = term_frequency + k1 * (1 - b + b * (doc_length / avg_doc_length))
            score += idf * (numerator / denominator)
    return score

print(IDF("english"))
print(mm25_ranking(["english"], 6415))
