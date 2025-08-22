import requests
api_url = "https://ai-interface.huggingface.co/models/distibert-base-uncased"
headers = {
    "Authorisation": "Bearer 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"
}
text = input("Enter text: ")
response = requests.post(api_url, headers=headers, json={"input":text})
if response.status_code == 200:
    result = response.json()
    print(f"Sentiment: {result[0]['label']} with confidence score: {result[0]['score']}")
else:
    print(f"Error: {response.status_code}")