import json
def report(valid_data,invalid_data,breached_data):
    combined_data={
        "valid_data":valid_data,
        "invalid_data":invalid_data,
        "breached Data":breached_data
    }
    with open ("report.json","w") as file:
        json.dump(combined_data,file,indent=4)