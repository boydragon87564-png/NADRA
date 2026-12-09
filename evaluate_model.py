
from ai_model import predict_service

test_cases = [
    ("Can I renew my identity card?", "CNIC Renewal"),
    ("I need a child registration certificate", "B-Form"),
    ("Where can I get my family certificate?", "FRC"),
    ("I want to renew my CNIC", "CNIC Renewal"),
    ("Can I apply for a B Form?", "B-Form"),
    ("I need an FRC", "FRC"),
    ("Tell me about the weather", None)
]

correct = 0

for question, expected in test_cases:
    predicted, score = predict_service(question)

    result = "PASS" if predicted == expected else "FAIL"

    if result == "PASS":
        correct += 1

    print("------------------------------------")
    print("Question:", question)
    print("Expected:", expected)
    print("Predicted:", predicted)
    print("Similarity Score:", round(score, 3))
    print("Result:", result)

print("\n====================================")
print("Correct Predictions:", correct, "/", len(test_cases))
print("Overall Test Accuracy:", round((correct / len(test_cases)) * 100, 2), "%")
