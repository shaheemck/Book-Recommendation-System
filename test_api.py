import requests
import sys

def main():
    try:
        print("Testing /chat...")
        res = requests.post("http://127.0.0.1:8000/chat", json={"message": "hello there!"})
        print("Chat hello:", res.json())

        res = requests.post("http://127.0.0.1:8000/chat", json={"message": "catch you later!!"})
        print("Chat goodbye:", res.json())

        res = requests.post("http://127.0.0.1:8000/chat", json={"message": "who are you?"})
        print("Chat identity:", res.json())

        res = requests.post("http://127.0.0.1:8000/chat", json={"message": "I love playing tennis"})
        print("Chat fallback:", res.json())

        print("Testing /recommend...")
        res = requests.post("http://127.0.0.1:8000/recommend", json={"genre": "fiction"})
        print("Recommend fiction:", res.json())

        res = requests.post("http://127.0.0.1:8000/recommend", json={"genre": "grow"})
        print("Recommend grow (expected self-growth):", res.json())
        
        # Test fuzzy matching
        res = requests.post("http://127.0.0.1:8000/recommend", json={"genre": "productivity cal"})
        print("Recommend productivity cal (expected Deep Work):", res.json())
    except Exception as e:
        print("Error:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
