import requests

url = "http://192.168.56.104:8086/api/v2/write"
params = {
    "org": "swarm",
    "bucket": "system",
    "precision": "s"
}
headers = {
    "Authorization": "Token cWgg9KLANcuCims0eqp9gMX2xMEJlBKxPrQDM0uFkAzsJTcE6MUwFtAF5DhThA1TeGIWRnnTR3bx34JbvOEHnw==",
    "Content-Type": "text/plain; charset=utf-8"
}
data = "temperature,location=room1 value=23.5"

response = requests.post(url, params=params, headers=headers, data=data)

print("Status Code:", response.status_code)
print("Response Text:", response.text)
