import random
import json
import string
password_chars = string.ascii_letters + string.digits + string.punctuation
password = "".join(random.choices(password_chars, k=12))
user_data = {
    "name": "John Doe",
    "age": 34,
    "email": "john.doe@example.com",
    "password": password
}
filename = "user.json"
with open(filename, "w", encoding="utf-8") as f:
    json.dump(user_data, f, indent=4, ensure_ascii=False)
with open(filename, "r", encoding="utf-8") as f:
    loaded_data = json.load(f)
print(json.dumps(loaded_data, indent=4, ensure_ascii=False))