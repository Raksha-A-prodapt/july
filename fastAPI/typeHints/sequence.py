#race role, action,context,expectation
from typing import Sequence

def process_management(message:Sequence[str])->None:
    print("Message Received")
    for m in message:
        print(m)

text=[
    "Hello",
    "How are you?",
    "Working With FastAPI"

]

text_tuple=(
    "Checking the input"
    "Tuple input"
    "Working or not"
    )

process_management(text)
process_management(text_tuple)