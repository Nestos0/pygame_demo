import json

with open("./ships-hero.json") as f:
    data = json.load(f)
print(data["entities"])
print(data["entities"]['anims'])
