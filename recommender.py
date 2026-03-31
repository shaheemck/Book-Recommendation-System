from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_recommendations(query, books, top_k=3):
    if not books or not query.strip():
        return []
        
    # Combine title, genre, and author to form a "document" for each book
    documents = [
        f"{book.get('title', '')} {book.get('genre', '')} {book.get('author', '')}".lower()
        for book in books
    ]
    
    # Add the query as the last document
    documents.append(query.lower())
    
    # Create the TF-IDF matrix
    vectorizer = TfidfVectorizer(stop_words='english')
    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
    except ValueError:
        # e.g., if vocabulary is empty because only stop words were provided
        return []
    
    # Calculate cosine similarity between the query (last vector) and all books
    cosine_sim = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1]).flatten()
    
    # Get the indices of the top-k most similar books
    related_docs_indices = cosine_sim.argsort()[::-1]
    
    # Filter based on a minimum similarity threshold
    recommendations = []
    for idx in related_docs_indices:
        if cosine_sim[idx] > 0.01:  # Small threshold to exclude completely irrelevant books
            book_copy = books[idx].copy()
            # book_copy['similarityScore'] = float(cosine_sim[idx]) # Optional debug info
            recommendations.append(book_copy)
            
        if len(recommendations) >= top_k:
            break
            
    return recommendations
