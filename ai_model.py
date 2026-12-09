
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from training_data import training_examples


# Prepare training questions
questions = []
labels = []

for service, examples in training_examples.items():

    for example in examples:
        questions.append(example)
        labels.append(service)


# Convert text into numerical features
vectorizer = TfidfVectorizer()

training_vectors = vectorizer.fit_transform(questions)


# Predict the service in a new question
def predict_service(user_question):

    question_vector = vectorizer.transform([user_question])

    similarities = cosine_similarity(
        question_vector,
        training_vectors
    )

    best_match_index = similarities.argmax()

    confidence = similarities[0][best_match_index]

    if confidence < 0.25:
        return None, confidence

    predicted_service = labels[best_match_index]

    return predicted_service, confidence
