import tokenize_and_stem_pipeline
import pickle
import ranking

with open("inverted_index.pkl", "rb") as f:
    words_dict = pickle.load(f)
    
    
def search(input_string):
    tokens = tokenize_and_stem_pipeline.tokenize_text(input_string)
    scoresList = {}
    
    for token in tokens:
        if token in words_dict:
            for doc_id, frequency in words_dict[token].items():
                score = ranking.bm25_ranking(words_dict, token)
                scoresList.append(score)
                scoresList[doc_id] = scoresList.get(doc_id, 0) + score
                
    sorted_results = sorted(scoresList.items(), key=lambda item: item[1], reverse=True)
    return sorted_results
