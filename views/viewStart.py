

#lIBRERÍAS UTILIZADAS#
import tkinter as tk
from tkinter import ttk
from datetime import datetime

from viewReservation import ReservationUI
import calendar

class startUi:
    def __init__(self, root, clients, rooms):
        self.root = root
        self.root.title("Sistema de Reservaciones - Hotel")
        self.root.geometry("750x750")
        self.root.configure(bg='#f0f0f0')
        self.root.resizable(True, True)
        self.clients= clients
        self.rooms = rooms

        self.create_widgets()

    def create_widgets(self):
        # === ENCABEZADO ===
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=70)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(header_frame, 
                              text="🏨 Registro de Reservación",
                              font=('Arial', 20, 'bold'),
                              fg='white', bg='#2c3e50')
        title_label.pack(expand=True)
        
        # === CONTENEDOR PRINCIPAL ===
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)


        #BOTONES PRINCIPALES

        button_frame = tk.Frame(main_container, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=10)  # menos padding para que se vea en pantallas pequeñas
         # Botón Crear Reservación
        create_btn = tk.Button(
            button_frame,
            text="Crear Reservación",
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command= lambda: self.onPressButton("Crear Reservación")

        )
        create_btn.pack(side='left', padx=10, pady=10)

        # Botón Limpiar Formulario
        edit_btn = tk.Button(
            button_frame,
            text="Editar reservación",
            font=('Arial', 12, 'bold'),
            bg='#f39c12',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command= lambda: self.onPressButton("edit")
        )
        edit_btn.pack(side='left', padx=10, pady=10)

        # Botón Cancelar
        cancel_btn = tk.Button(
            button_frame,
            text="Cancelar reservación",
            font=('Arial', 12, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command= lambda: self.onPressButton("Cancelar reservación")
        )
        cancel_btn.pack(side='left', padx=10, pady=10)

        #boton para buscar reservación 
        search_btn = tk.Button(
            button_frame,
            text="Buscar reservación",
            font=('Arial', 12, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command= lambda: self.onPressButton("Buscar reservación")
        )
        search_btn.pack(side='left', padx=10, pady=10)

    
    def onPressButton(self, event):
        if event == "crear reservación":
            root = tk.Tk()
            window = ReservationUI(self.root, self.rooms, self.clients)
            
            
            # Centrar la ventana en la pantalla
            root.update_idletasks()
            width = root.winfo_width()
            height = root.winfo_height()
            x = (root.winfo_screenwidth() // 2) - (width // 2)
            y = (root.winfo_screenheight() // 2) - (height // 2)
            root.geometry(f'{width}x{height}+{x}+{y}')
            root.mainloop()
