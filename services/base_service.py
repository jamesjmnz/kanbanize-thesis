import json
import os

DATA_PATH = os.path.join(os.path.dirname(__file__), "data.json")
EMOJI_PATH = os.path.join(os.path.dirname(__file__), "emojis.json")

def load_data():
    print(DATA_PATH)
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)
    
def save_data(data):
    with open(DATA_PATH, "w") as f:
        json.dump(data, f, indent=4)


def load_emoji():
    with open(EMOJI_PATH, "r", encoding="utf-8") as f:
        return json.load(f)