from typing import *
# from typing import List,Optional,TypeDict
class UserProfile(TypedDict):
    id:int
    name:int
    email:int
    bio:Optional[str] #its entry is optional, 

def format_user_profile(users:List[UserProfile])-> List[str]:
    return [f"{u['name']} ({u['email']})" for u in users]
#print(format_user_profile([1,"xyz","xyz@gmail.com"]))

users=[
    {
        "id":1,
        "name":"Alice",
        "email":"alice@gmail.com",
        "bio":None

    },
    {
      "id":2,
      "name":"Bob",
      "email":"Bob@gmail.com",
      "bio":"Im a software Developer"

    }
]
print(format_user_profile(users))