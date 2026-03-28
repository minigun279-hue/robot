import json

def load():
    with open("data/users.json", "r") as f:
        return json.load(f)

def save(data):
    with open("data/users.json", "w") as f:
        json.dump(data, f, indent=4)

def get_user(data, user_id):
    user_id = str(user_id)

    if user_id not in data:
        data[user_id] = {
            "xp": 0,
            "level": 1,
            "money": 1000
        }

    return data[user_id]