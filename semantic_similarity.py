from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

sentence1 = "Gina chooses what she and her sister will watch on Netflix."
sentence2 = "When Gina chooses, she watches the show by herself"  # 0.17
# sentence3 = "When Gina chooses, they watch the show together"  # 0.19
# sentence4 = "When Gina chooses, they watches the show together"  # 0.12
# sentence5 = "When Gina chooses, she and her sister watch the show together"  # 0.46
# sentence6 = "When Gina chooses, her sisters watches the show together"  # 0.17
sentences1 = [sentence1, sentence2]
vectorizer1 = TfidfVectorizer()
tfidf_matrix1 = vectorizer1.fit_transform(sentences1)
cosine_sim1 = cosine_similarity(tfidf_matrix1[0], tfidf_matrix1[1])

sentences2 = [sentence1, sentence6]
vectorizer2 = TfidfVectorizer()
tfidf_matrix2 = vectorizer2.fit_transform(sentences2)
cosine_sim2 = cosine_similarity(tfidf_matrix2[0], tfidf_matrix2[1])

print(f"cosine_sim: {cosine_sim1}")
print(f"cosine_sim: {cosine_sim2}")
