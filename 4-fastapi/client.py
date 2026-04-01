### client
import requests
import json

if __name__ == "__main__":
    with requests.get("http://localhost:8001/users/stream", stream=True) as response:
        for chunk in response.iter_content(chunk_size=None, decode_unicode=True):
            # print(chunk)
            print("Received message:", json.loads(chunk))
