from utils.generateId import generateId

class reservation():
    def __init__(self, habitacion, cliente, cost, year, dayArrive, monthArrive, dayLeave, monthLeave, dateReservation):
        self.id = generateId()
        self.habitacion = habitacion
        self.cliente = cliente 
        self.year = year
        self.dayArrive = dayArrive
        self.monthArrive = monthArrive
        self.dayLeave = dayLeave
        self.monthLeave = monthLeave
        self.cost = cost
        self.dateReservation = dateReservation

    
    def __str__(self):
        return f"ID: {self.id}, Habitación: {self.habitacion}, Cliente: {self.cliente}, Fecha de Reserva: {self.dateReservation}, Costo: {self.cost}"