import json
import os

class Saving_Data_error(Exception):
    pass

expense_json = "expense.json"


def get_from_json(file=expense_json):
    try:
        if not os.path.exists(file):
          return []     
        else:
            with open(file,'r') as f:
                return json.load(f)
    except json.JSONDecodeError:
            print("⚠️ JSON file is empty or corrupted. Returning empty list.")
            return []
    except Exception as e:
        print(f"⚠️ Unexpected error: {e}")
        return []



def save_to_json(data,file=expense_json):
    try:
        with open(file,'w') as f:
            json.dump(data,f,indent=4)
    except Exception as e:
        raise Saving_Data_error(f"⚠️ Error saving data: {e}")
    finally:
        print("🔄 Save operation completed.")
