# LIBRERÍAS UTILIZADAS
import tkinter as tk
from tkinter import ttk
from datetime import datetime
import calendar
from .viewReservation import ReservationUI
from .showReservation import ReservationSearchUI
# MODELOS
from controllers.reservationController import deleteReservation
from controllers.reservationController import listReservations  
from controllers.reservationController import getReservation


class startUi:
    def __init__(self, root, clients, rooms):
        self.root = root
        self.root.title("Sistema de Reservaciones - Hotel")
        self.root.geometry("750x750")
        self.root.configure(bg='#f0f0f0')
        self.root.resizable(True, True)
        self.clients = clients
        self.rooms = rooms

        self.create_widgets()

    def showStartUi(self):
        """Reconstruye la ventana principal"""
        for widget in self.root.winfo_children():
            widget.destroy()
        self.__init__(self.root, self.clients, self.rooms)

    def create_widgets(self):
        # === ENCABEZADO ===
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=70)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="🏨 Sistema de Reservaciones",
            font=('Arial', 20, 'bold'),
            fg='white', bg='#2c3e50'
        )
        title_label.pack(expand=True)

        # === CONTENEDOR PRINCIPAL ===
        main_container = tk.Frame(self.root, bg='#f0f0f0')
        main_container.pack(fill='both', expand=True, padx=20, pady=20)

        # === BOTONES PRINCIPALES ===
        button_frame = tk.Frame(main_container, bg='#f0f0f0')
        button_frame.pack(fill='both', expand=True)

        # Lista de botones: texto, color, evento
        buttons = [
            ("Crear Reservación", "#27ae60", "Crear reservación"),
            ("listar reservaciones", "#f39c12", "edit"),
            ("Buscar Reservación", "#3498db", "Buscar reservación")
        ]

        # Crear cada botón ocupando todo el ancho
        for text, color, event_name in buttons:
            btn = tk.Button(
                button_frame,
                text=text,
                font=('Arial', 14, 'bold'),
                bg=color,
                fg='white',
                padx=15,
                pady=15,
                cursor='hand2',
                relief='raised',
                bd=3,
                command=lambda e=event_name: self.onPressButton(e)
            )
            btn.pack(fill='x', pady=10)  # fill='x' para ancho completo, pady para separación

    def onPressButton(self, event):
        if event == "Crear reservación":
            # Limpiar ventana
            for widget in self.root.winfo_children():
                widget.destroy()
            # Abrir la interfaz de reservaciones con callback para volver
            ReservationUI(self.root, self.rooms, self.clients, goBackCallback=self.showStartUi)

        elif event == "Buscar reservación":
            for widget in self.root.winfo_children():
                widget.destroy()
            # Abrir la interfaz de reservaciones con callback para volver
            ReservationSearchUI(self.root, goBackCallback=self.showStartUi)
        elif event == "Listar reservaciones":
            listReservations(self.root, self.clients, self.rooms)