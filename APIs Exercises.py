# Answer
import requests
import json
import sys

if len(sys.argv) != 2:
    sys.exit("Provide exactly one search term")

term = sys.argv[1]
response = requests.get(f"https://itunes.apple.com/search?entity=song&limit=1&term={term}")
data = response.json()
for result in data["results"]:
    print(result["trackName"])
