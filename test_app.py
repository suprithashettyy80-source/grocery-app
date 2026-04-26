import requests

url = "http://127.0.0.1:5000/add"

data = {"item": "milk"}

response = requests.post(url, json=data)

result = response.json()

assert result["added"] == "milk"
assert "bread" in result["recommendations"]

print("Test Passed")