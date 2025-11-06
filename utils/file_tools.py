import json
import os

class Saving_Data_error(Exception):
    pass

expense_json = "expense.json"


def save_to_json(data,file=expense_json):
    try:
        with open(file,'w',newline="") as f:
            json.dump(data,f,indent=4)
    except Saving_Data_error("Data couldn't be saved") as e:
        print("Error", e)

def get_from_json(file=expense_json):
    if not os.path.exists(file):
        []     
    else:
        with open(file,'r') as f:
            return json.load(f)
        