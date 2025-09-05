import tkinter as tk
from views.viewStart import startUi
from views.viewReservation import ReservationUI
from models.client import clients 
from models.room import rooms



def main():
    root = tk.Tk()
    app = startUi(root,clients,rooms)
    
    # Centrar la ventana en la pantalla
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'{width}x{height}+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main() 