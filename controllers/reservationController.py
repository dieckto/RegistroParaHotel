#MODULOS UTILIZADOS#
from models.reservation import reservation
from utils.calculateCost import calculateCost 
from utils.persistenceData import saveReservationData
from utils.generateDateReservationFormat import dateReservationFormat 
from utils.persistenceData import saveReservationData
from utils.validateDate import validateDate
from utils.validateField import validateFields 
from utils.validateReservation import validateReservation

#librerias
import json
import os       

def createReservation(habitacionId, clienteId, year, monthArrive, monthLeave, dayArrive, dayLeave, cost):
    try:
        if validateDate(dayLeave, dayArrive):
            return -1
        elif validateFields(habitacionId, clienteId, year, monthArrive, monthLeave, dayArrive, dayLeave):
            return -2
        elif validateReservation(dayArrive, monthArrive, year, dayLeave, monthLeave, habitacionId):
            return -3
        else:
            dateReservation = dateReservationFormat(dayArrive, monthArrive, year, dayLeave, monthLeave)
            reservation_instance = reservation(habitacionId, clienteId, cost, year, dayArrive, monthArrive, dayLeave, monthLeave, dateReservation)
            saveReservationData(reservation_instance)
            return reservation_instance
    
    except Exception as e:
        print(f"Error creating reservation: {e}")

def updateReservation(reservationId, new_habitacionId=None, new_dateReservation=None):
    with open('data/reservations.json', 'r', encoding='utf-8') as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            print("Error: No se pudo leer el archivo de reservaciones.")
            return False
        
    for res in data:
        if res["id"] == reservationId:
            res["habitacion"] = new_habitacionId
            res["dateReservation"] = new_dateReservation
            
            with open('data/reservations.json', 'w', encoding='utf-8') as file:
                json.dump(data, file, indent=4, ensure_ascii=False)
            return True 

def deleteReservation(reservationId):
    with open('data/reservations.json', 'r', encoding='utf-8') as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            print("Error: No se pudo leer el archivo de reservaciones.")
            return False
        
    new_data = [res for res in data if res["id"] != reservationId]
    
    if len(new_data) == len(data):
        print("Error: Reservación no encontrada.")
        return False
    
    with open('data/reservations.json', 'w', encoding='utf-8') as file:
        json.dump(new_data, file, indent=4, ensure_ascii=False)
    
    return True

def getReservation(reservationId):
    if not os.path.exists('data/reservations.json'):
        print("Error: El archivo de reservaciones no existe.")
        return None

    with open('data/reservations.json', 'r', encoding='utf-8') as file:
        try:
            data = json.load(file)
        except json.JSONDecodeError:
            print("Error: No se pudo leer el archivo de reservaciones.")
            return None
        
    for res in data:
        if res["id"] == reservationId:
            return res
    
    print("Error: Reservación no encontrada.")
    return None

def listReservations():
    if not os.path.exists('data/reservations.json'):
        print("Error: El archivo de reservaciones no existe.")
        return []

    with open('data/reservations.json', 'r', encoding='utf-8') as file:
        try:
            data = json.load(file)
            return data
        except json.JSONDecodeError:
            print("Error: No se pudo leer el archivo de reservaciones.")
            return []



