# Librerías utilizadas
import json
import os

def generateId(filename='data/reservations.json'):
    try:
        if os.path.exists(filename):
            with open(filename, 'r', encoding='utf-8') as file:
                try:
                    data = json.load(file)
                    if not data:  
                        return 1
                   
                    max_id = max(res["id"] for res in data if "id" in res)
                    return max_id + 1
                except json.JSONDecodeError:
                    return 1
        else:
            return 1
    except Exception as e:
        print(f"Error generating ID: {e}")
        return 1
