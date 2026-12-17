import json
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9 ]', '', text)
    return text

class FAQChatbot:
    def __init__(self, faq_file='faqs.json'):
        with open(faq_file, encoding='utf-8') as f:
            self.faqs = json.load(f)
        self.questions = [preprocess(f['question']) for f in self.faqs]
        self.vectorizer = TfidfVectorizer()
        self.vectors = self.vectorizer.fit_transform(self.questions)

    def get_answer(self, user_input):
        user_vec = self.vectorizer.transform([preprocess(user_input)])
        scores = cosine_similarity(user_vec, self.vectors)
        best_idx = scores.argmax()
        best_score = scores[0][best_idx]
        if best_score < 0.2:
            return "Sorry , I Don't Understand. Please contact Admission office contact - 044-12345678"
        return self.faqs[best_idx]['answer']