import json

a = input("Enter JSON String: ")

d = json.loads(a)

print("Original Theme =", d["settings"]["theme"])

d["settings"]["theme"] = "dark"

print("Updated JSON")
print(json.dumps(d, indent=4))