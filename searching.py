import tokenize_and_stem_pipeline
import pickle
import ranking

with open("inverted_index.pkl", "rb") as f:
    words_dict = pickle.load(f)


def search(input_string, top_n=10):
    tokens = tokenize_and_stem_pipeline.tokenize_text(input_string)
    
    #find candidate documents — any doc containing at least one query term
    candidate_doc_ids = set()
    for token in tokens:
        if token in words_dict:
            candidate_doc_ids.update(words_dict[token].keys())
    
    #score each candidate document using the full query
    scores = {}
    for doc_id in candidate_doc_ids:
        score = ranking.bm25_ranking(tokens, doc_id)
        scores[doc_id] = score
    
    #sort by score and return results
    sorted_results = sorted(scores.items(), key=lambda item: item[1], reverse=True)
    return sorted_results[:top_n]