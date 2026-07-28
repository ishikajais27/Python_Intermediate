import requests

a = input("Enter API URL: ")

try:
    r = requests.get(a, timeout=5)

    if r.status_code == 200:
        print("Data Received")
        print(r.json())
    else:
        print("Failed")
        print("Status Code =", r.status_code)

except requests.exceptions.ConnectionError:
    print("Connection Error")

except requests.exceptions.Timeout:
    print("Request Timed Out")

except Exception as e:
    print("Error =", e)