import json
# Python to JSON 
team = [
{"name": "Priya", "role": "AI Engineer"},
{"name": "Arjun", "role": "Data Analyst"}
]

with open("team.json", "w") as f:
    json.dump(team, f, indent=2) 
# JSON to Python 

with open("team.json", "r") as f:
    loaded = json.load(f)

print(loaded[0]["name"]) 

# For string version
api_text = '{"content": "Hello!", "tokens": 5}'
data = json.loads(api_text)
print(data["content"])