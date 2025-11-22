import requests
class SimpleAPIClient:
    def __init__(self):
        self.base_url = "https://jsonplaceholder.typicode.com"
    # Method to fetch posts
    def get_posts(self):
        url = f"{self.base_url}/posts"
        response = requests.get(url)
        if response.status_code == 200:
            return response.json()   # Return the list of posts
        else:
            print("Failed to fetch posts")
            return None
    # Method to create a new post
    def create_post(self, title, body, user_id):
        url = f"{self.base_url}/posts"
        data = {
            "title": title,
            "body": body,
            "userId": user_id
        }
        response = requests.post(url, json=data)
        if response.status_code == 201:
            return response.json()   # Return the created post
        else:
            print("Failed to create post")
            return None
# Using the SimpleAPIClient
client = SimpleAPIClient()
# Fetch posts
posts = client.get_posts()
if posts:
    print("First 5 Posts:")
    for post in posts[:5]:
        print(post["title"])
# Create a new post
new_post = client.create_post("My Title", "This is my new post.", 1)
if new_post:
    print("\nCreated Post:")
    print(new_post)
