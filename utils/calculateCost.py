def calculateCost(month_arrive, month_leave, day_arrive, day_leave, price):
    cost = price * ( (month_leave - month_arrive) * 30 + (day_leave - day_arrive) )  # Ejemplo de cálculo de costo
    return cost 
