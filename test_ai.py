
from ai_model import predict_service

questions = [
    "Can I get my identity card renewed?",
    "I need a child registration certificate",
    "Where can I get my family certificate?",
    "I want information about something unrelated"
]

for question in questions:

    service, confidence = predict_service(question)

    print("\nQuestion:", question)
    print("Predicted service:", service)
    print("Similarity score:", round(confidence, 3))
