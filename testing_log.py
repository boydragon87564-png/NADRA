
import pandas as pd

testing_results = [
    {
        "Test ID": 1,
        "Test Area": "Dashboard",
        "Test Description": "Check dashboard statistics and records",
        "Expected Result": "Statistics and sample records display correctly",
        "Actual Result": "Working correctly",
        "Status": "PASS"
    },
    {
        "Test ID": 2,
        "Test Area": "Service Search",
        "Test Description": "Search for CNIC Renewal availability",
        "Expected Result": "Matching service information appears",
        "Actual Result": "Working correctly",
        "Status": "PASS"
    },
    {
        "Test ID": 3,
        "Test Area": "Centre Directory",
        "Test Description": "View NADRA sample centre information",
        "Expected Result": "Centre details display correctly",
        "Actual Result": "Working correctly",
        "Status": "PASS"
    },
    {
        "Test ID": 4,
        "Test Area": "AI Assistant",
        "Test Description": "Recognize user service requests",
        "Expected Result": "Correct service is identified",
        "Actual Result": "6 out of 7 test cases passed",
        "Status": "PARTIAL"
    },
    {
        "Test ID": 5,
        "Test Area": "Conversation Memory",
        "Test Description": "Understand city in a follow-up message",
        "Expected Result": "Assistant remembers the pending service",
        "Actual Result": "Working correctly",
        "Status": "PASS"
    }
]

df = pd.DataFrame(testing_results)

print("\nNADRA SmartAssist - Prototype Testing Log\n")
print(df.to_string(index=False))

df.to_csv("testing_log.csv", index=False)

print("\nTesting log saved successfully!")
