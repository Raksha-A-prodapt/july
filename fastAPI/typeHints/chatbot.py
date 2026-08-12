#ai chatbot receiving multiple inputs
from typing import Union, Sequence
inputData = Union[str,bytes]
def chatbots(inputs:Sequence[inputData]):
    for item in inputs:
        if isinstance(item,str):
            print("User TEXT: ",item)
        else:
            print("Image Uploaded: (",len(item),"bytes)")

conversation=(
    "Hi",
    "Show me nearby restaurant",
    b'\x89PNG',
    "Explain  this image"
)
#b'\xff\xd8\xff'- has 3 bytes -jpeg

chatbots(conversation)