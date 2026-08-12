import csv
from dateutil import parser
from datetime import datetime, timedelta
from report import report
invalid_data=[]
breached_data=[]
valid_data=[]
def valid(row):
    if not row["ticket_id"]:
          invalid_data.append(row)
          return False
    elif (int(row["sla_hours"]) <0):
         invalid_data.append(row)
         return False
    elif row["priority_raw"] not in ["low","medium", "high", "critical"]:
         invalid_data.append(row)
         return False
    elif (row["created_at"]):
        try:
             parser.parse(row["created_at"])
        except(ValueError,TypeError):
             invalid_data.append(row)
             return False
             
    return True


def breach(row):
    now = datetime(2026, 7, 23, 12, 23)
    created_time = datetime.strptime(row["created_at"], "%Y-%m-%d %H:%M:%S")
    sla_expiration = created_time + timedelta(hours=int(row["sla_hours"]))
    if sla_expiration < now and row["status"] != "closed":
        return True
    breached_data.append(row)
    return False

def read_data():
    
    c=0
    with open("data.csv","r",newline="") as f:
              read_data=csv.DictReader(f)
              for row in read_data:
                if(valid(row) and  breach(row)):
                     if(row["priority_raw"]=="low"):
                          row["priority_Score"]=1
                     elif(row["priority_raw"]=="medium"):
                          row["priority_Score"]=2
                     elif(row["priority_raw"]=="high"):
                          row["priority_Score"]=3
                     elif(row["priority_raw"]=="critical"):
                          row["priority_Score"]=4
                        
                     print(row)
                     valid_data.append(row)
                     c+=1
    # print(f"Invalid :\n {invalid_data}")
    # print(f"Breached Data :\n {breached_data}")
    print(f"Total beached: {len(breached_data)}")
    print(f"Total Invalid: {len(invalid_data)}")
    print(f"total Valid data: {c}")
    total=c+len(breached_data)+len(invalid_data)
    if(len(invalid_data)>(0.1*total)):
         pass

def write_into_report():
     report(valid_data,invalid_data,breached_data)