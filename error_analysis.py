# from sentence_transformers import SentenceTransformer
# model = SentenceTransformer('all-MiniLM-L6-v2')
#
# options = ["ground", "street", "trees", "roof", "in the garbage"]
# correct = "trees"
#
# # Which incorrect option is closest to the correct answer?
# embeddings = model.encode(options)
# similarities = embeddings @ model.encode(correct)
# print(dict(zip(options, similarities)))

# # Minimal spaCy example
# # import spacy
# # nlp = spacy.load("en_core_web_sm")
# # doc = nlp("Where are leaves best left?")
# # for token in doc:
# #     print(f"{token.text}: {token.dep_} → {token.head.text}")

# import nltk
# import os
# from nltk.tokenize import word_tokenize
# # nltk.download('punkt')
# # nltk.download('averaged_perceptron_tagger')
# nltk.download()
# # nltk.download('averaged_perceptron_tagger_eng')
# nltk.data.path.append(r'C:\Users\Zhanghandan\AppData\Roaming\nltk_data')
#
# # 2. Verify the files exist (optional)
# print("Punkt exists:", os.path.exists(r'C:\Users\Zhanghandan\AppData\Roaming\nltk_data\tokenizers\punkt'))
# print("Tagger exists:", os.path.exists(r'C:\Users\Zhanghandan\AppData\Roaming\nltk_data\taggers\averaged_perceptron_tagger'))
#
# # Tokenize and tag POS
# sentence = "Gina chooses what she and her sister will watch on Netflix three times as often as her sister does. If her sister watches a total of 24 shows on Netflix per week, and each show is 50 minutes long, how many minutes of Netflix does Gina get to choose?"
# tokens = word_tokenize(sentence)
# pos_tags = nltk.pos_tag(tokens)
#
# for token, tag in pos_tags:
#     print(f"{token:<12} {tag:<10} {nltk.help.upenn_tagset(tag)}")


"""Measure the relationship between two sentences"""
from transformers import AutoTokenizer, AutoModel
import torch
import torch.nn.functional as F

# Load pre-trained model and tokenizer
model_name = "bert-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)

# sentence1 = "Gina chooses what she and her sister will watch on Netflix."
# sentence2 = "Her sister watches 24 shows per week."
# sentence3 = "They watch 24 shows per week."
sentence1 = "Gina chooses what she and her sister will watch on Netflix."
sentence2 = "When Gina chooses, she watches the show by herself"  # 0.74
sentence3 = "When Gina chooses, they watch the show together"  # 0.75
# sentence4 = "When Gina chooses, they watches the show together"  # 0.74
# sentence5 = "When Gina chooses, she and her sister watch the show together"  # 0.80

def get_embedding(text):
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        outputs = model(**inputs)
    return torch.mean(outputs.last_hidden_state, dim=1)

embedding1 = get_embedding(sentence1)
embedding2 = get_embedding(sentence2)
embedding3 = get_embedding(sentence3)

similarity1 = F.cosine_similarity(embedding1, embedding2).item()
similarity2 = F.cosine_similarity(embedding1, embedding3).item()
print(f"Semantic Similarity1: {similarity1:.2f}")
print(f"Semantic Similarity2: {similarity2:.2f}")