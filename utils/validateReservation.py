import json
import os
from datetime import date

def validateReservation(dayArrive, monthArrive, year, dayLeave, monthLeave, habitacionId, filename='data/reservations.json'):
    """
    Valida si una habitación está disponible entre las fechas indicadas.
    Retorna True si está disponible, False si hay conflicto.
    """
    
    # Convertimos las fechas a objetos date
    try:
        new_start = date(year, monthArrive, dayArrive)
        new_end = date(year, monthLeave, dayLeave)
    except ValueError:
        raise ValueError("Fechas inválidas")

    # Si el archivo no existe, significa que no hay reservas, así que está disponible
    if not os.path.exists(filename):
        return False

    with open(filename, 'r', encoding='utf-8') as file:
        try:
            reservations = json.load(file)
        except json.JSONDecodeError:
            reservations = []

    for res in reservations:
        if res['habitacion'] != habitacionId:
            continue

        # Fechas existentes
        existing_start = date(res['year'], res['monthArrive'], res['dayArrive'])
        existing_end = date(res['year'], res['monthLeave'], res['dayLeave'])

        # Comprobamos si hay superposición
        # Nota: se permite que la nueva llegada coincida con la salida anterior
        if new_start < existing_end and new_end > existing_start:
            return True  # Hay conflicto

    return False  # No hay conflictos
