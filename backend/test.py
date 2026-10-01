import requests

response = requests.put(
    "http://127.0.0.1:5000/users/5",
    json={
        "name":"Sekiro",
        "email":"utkarsh.meshram24@vit.edu"
    }
)

print(response.status_code)
print(response.text)

