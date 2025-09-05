import tkinter as tk
from tkinter import ttk

from controllers.reservationController import listReservations

class ReservationSearchUI:
    def __init__(self, root, goBackCallback=None):
        """
        Args:
            root (tk.Tk): ventana principal
            reservations (list[dict]): lista de reservaciones
            goBackCallback (function, optional): función para volver a la interfaz principal
        """
        self.root = root
        self.reservations = listReservations()
        self.goBackCallback = goBackCallback

        self.root.title("Buscar Reservaciones")
        self.root.geometry("800x600")
        self.root.configure(bg='#f0f0f0')

        self.create_widgets()

    def create_widgets(self):
        # === ENCABEZADO ===
        header_frame = tk.Frame(self.root, bg='#2c3e50', height=60)
        header_frame.pack(fill='x')
        header_frame.pack_propagate(False)

        title_label = tk.Label(
            header_frame,
            text="🔍 Buscar Reservaciones",
            font=('Arial', 18, 'bold'),
            fg='white', bg='#2c3e50'
        )
        title_label.pack(expand=True)

        # === BARRA DE BÚSQUEDA ===
        search_frame = tk.Frame(self.root, bg='#f0f0f0', pady=10)
        search_frame.pack(fill='x')

        tk.Label(search_frame, text="Buscar:", font=('Arial', 12), bg='#f0f0f0').pack(side='left', padx=(10, 5))

        self.search_var = tk.StringVar()
        search_entry = tk.Entry(search_frame, textvariable=self.search_var, font=('Arial', 12), width=40)
        search_entry.pack(side='left', padx=(0, 10))
        search_entry.bind("<KeyRelease>", lambda event: self.update_results())

        back_btn = tk.Button(search_frame, text="🏠 Volver", font=('Arial', 12, 'bold'),
                             bg='#3498db', fg='white', padx=10, pady=5, command=self.goBack)
        back_btn.pack(side='right', padx=10)

        # === PANEL DE RESULTADOS ===
        self.results_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.results_frame.pack(fill='both', expand=True, padx=20, pady=10)

        # Scrollbar
        self.canvas = tk.Canvas(self.results_frame, bg='#f0f0f0')
        self.scrollbar = ttk.Scrollbar(self.results_frame, orient='vertical', command=self.canvas.yview)
        self.scrollable_frame = tk.Frame(self.canvas, bg='#f0f0f0')

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Mostrar todas las reservaciones al inicio
        self.update_results()

    def format_reservation(self, reservation):
        """
        Formatea cómo se mostrará cada reservación en el cuadro.
        """
        # Puedes personalizar esto según tus campos
        return f"Cliente: {reservation.get('cliente')}\n" \
               f"Habitación: {reservation.get('habitacion')}\n" \
               f"Fecha: {reservation.get('dayArrive')}/{reservation.get('monthArrive')}/{reservation.get('year')} " \
               f"-> {reservation.get('dayLeave')}/{reservation.get('monthLeave')}/{reservation.get('year')}\n" \
               f"Costo: ${reservation.get('cost')}"

    def update_results(self):
        # Limpiar resultados anteriores
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()

        term = self.search_var.get().lower()
        filtered = [r for r in self.reservations if term in str(r.get('cliente')).lower() 
                    or term in str(r.get('habitacion')).lower()]

        if not filtered:
            tk.Label(self.scrollable_frame, text="No se encontraron reservaciones.",
                     font=('Arial', 12), bg='#f0f0f0', fg='gray').pack(pady=10)
            return

        for res in filtered:
            # Cuadro de la reservación
            res_frame = tk.Frame(self.scrollable_frame, bg='#ffffff', relief='raised', bd=2, padx=10, pady=10)
            res_frame.pack(fill='x', pady=5)

            # Info de reservación
            tk.Label(res_frame, text=self.format_reservation(res), font=('Arial', 12), bg='#ffffff', justify='left').pack(side='left', fill='x', expand=True)

            # Botones editar / eliminar
            btn_frame = tk.Frame(res_frame, bg='#ffffff')
            btn_frame.pack(side='right', padx=5)

            edit_btn = tk.Button(btn_frame, text="Editar", bg='#f39c12', fg='white',
                                 padx=10, pady=5, command=lambda r=res: self.edit_reservation(r))
            edit_btn.pack(side='top', pady=2)

            delete_btn = tk.Button(btn_frame, text="Eliminar", bg='#e74c3c', fg='white',
                                   padx=10, pady=5, command=lambda r=res: self.delete_reservation(r))
            delete_btn.pack(side='top', pady=2)

    # === PLACEHOLDER FUNCTIONS ===
    def edit_reservation(self, reservation):
        print("Editar reservación:", reservation)

    def delete_reservation(self, reservation):
        print("Eliminar reservación:", reservation)

    def goBack(self):
        if self.goBackCallback:
            self.goBackCallback()
