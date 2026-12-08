#import requests

#try:
#    response = requests.get("https://jsonplaceholder.typicode.com/users")

#    response.raise_for_status()
#    users = response.json()

#    for user in users:
#        print("Name:", user["name"])
#        print("Email:", user["email"])
#        print("City:", user["address"]["city"])
#        print("=======================")
#except requests.RequestException:
#    print("An error occurred while connecting to API")        

import requests

url = "https://jsonplaceholder.typicode.com/posts"

query = {
    "userId": 1
}

response = requests.get(url, params=query)

print(response.url)

posts = response.json()

for post in posts:
    print(post["title"])

import requests

url = "https://jsonplaceholder.typicode.com/posts"

new_post = {
    "userId" : 1,
    "title": "Learning Python",
    "body": "POST HTTP METHOD IN APIS"
}

response = requests.post(url, json=new_post)

print(response.status_code)
print(response.json())