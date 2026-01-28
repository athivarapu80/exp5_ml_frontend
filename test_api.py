import requests
import json

# Test the API with features: [5.1, 3.5, 1.4, 6.2]
url = 'http://localhost:5000/api/predict'
test_data = {
    "features": [5.1, 3.5, 1.4, 6.2]
}

response = requests.post(
    url, 
    json=test_data, 
    headers={'Content-Type': 'application/json'}
)

print("Status Code:", response.status_code)
print("Response:", json.dumps(response.json(), indent=2))
