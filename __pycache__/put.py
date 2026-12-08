import requests

url = "https://jsonplaceholder.typicode.com/posts/1"

updated_post = {
    "title": 'Updated post',
    "body": "Updated content",
    "userId": 1
}

response = requests.put(url, json=updated_post)

print(response.status_code)
print(response.json())

patched_post={
    "title": "Partially updated post",
}

response = requests.patch(url, json=patched-post)

print(response.status_code)
print(response.json())

response = requests