import json
import os

def saveReservationData(reservation, filename='data/reservations.json'):
    # Convertir el objeto a dict
    reservation_dict = {
        "id": reservation.id,
        "habitacion": reservation.habitacion,
        "cliente": reservation.cliente,
        "year": reservation.year,
        "dayArrive": reservation.dayArrive,
        "monthArrive": reservation.monthArrive,
        "dayLeave": reservation.dayLeave,
        "monthLeave": reservation.monthLeave,
        "dateReservation": reservation.dateReservation,
        "cost": reservation.cost
    }

    # Si el archivo ya existe, lo abrimos y cargamos los datos
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as file:
            try:
                data = json.load(file)
            except json.JSONDecodeError:
                data = []
    else:
        data = []

    # Agregamos la nueva reservación
    data.append(reservation_dict)

    # Guardamos todo otra vez
    with open(filename, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)
