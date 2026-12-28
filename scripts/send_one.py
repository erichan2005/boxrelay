import httpx

URL = "http://127.0.0.1:9000/webhook"

response = httpx.post(URL, json={"event_id": "evt-1", "pokemon": "Pikachu"}, timeout=5)
print("status code:", response.status_code)
print("reply:", response.json())
