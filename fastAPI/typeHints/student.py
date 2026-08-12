from typing import TypedDict
class Student(TypedDict):
    # {
    #     "id":int,
    #     "name":str,
    #     "age":int,

    # }
    id:int
    name:str
    age:int
stu1=Student(id=1,name="Alice",age=20)
stu2=Student(id="2",name="Bob",age=22)
print(stu1)
print(stu2)
#pip install mypy
# EXECUTE -. mypy student.py    