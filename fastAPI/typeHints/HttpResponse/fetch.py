import requests
BASE_URL="https://jsonplaceholder.typicode.com"

response=requests.get(f"{BASE_URL}/users/1")
print(response.status_code) #200
print(response.json())

#POST -create a new user
new_post={"title":"Hello","Body":"World","UserId":50}
response=requests.post(f"{BASE_URL}/posts",json=new_post)
print(response.status_code)#201
print(response.json())


#PATCH - partial updates
#put - update full record(like one complete row)
response=requests.patch(f"{BASE_URL}/posts/1",json={"title":"Updated"})
print(response.status_code)#200
print(response.json())

response=requests.delete(f"{BASE_URL}/posts/1")
print(response.status_code)
print(response.json())