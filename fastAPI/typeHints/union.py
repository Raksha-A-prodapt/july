from typing import Union

def process_input(data:Union[str,bytes])->None:
    if isinstance(data,str):
        print("Processing text: ",data)

    elif isinstance(data,bytes):
        print("Processing Image/Audio  Bytes: ",data)

process_input("Artifical Intelligence")
process_input(b'\x89PNG\r\n')
#non printable byte used to identify PNF Image



