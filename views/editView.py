#MODULOS UTILIZADOS#
from utils.calculateCost import calculateCost
from controllers.reservationController import createReservation




#lIBRERÍAS UTILIZADAS#
import tkinter as tk
from tkinter import ttk
from datetime import datetime
import calendar

class ReservationUI:
    def __init__(self, root, rooms, clients, cost=None, goBackCallback=None):
        self.root = root
        self.root.title("Sistema de Reservaciones - Hotel")
        self.root.geometry("750x750")
        self.root.configure(bg='#f0f0f0')
        self.root.resizable(True, True)
        self.goBack= goBackCallback
        self.cost= cost
        self.rooms = rooms if rooms is not None else []
        self.clients = clients if clients is not None else []

        # 👉 aquí se generan los mapas y listas de display
        self._build_indexes()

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
        


            # === INFORMACIÓN DE HABITACIÓN ===
        room_frame = tk.LabelFrame(main_container, 
                                text="📍 Selección de Habitación",
                                font=('Arial', 12, 'bold'),
                                bg='#f0f0f0', fg='#2c3e50',
                                padx=15, pady=10)
        room_frame.pack(fill='x', pady=(0, 15))

        tk.Label(room_frame, text="Habitación:", 
                bg='#f0f0f0', font=('Arial', 10)).grid(row=0, column=0, sticky='w', pady=5)

        self.room_var = tk.StringVar()
        room_combo = ttk.Combobox(room_frame, textvariable=self.room_var,
                                font=('Arial', 10), width=40, state='readonly')
        room_combo.grid(row=0, column=1, sticky='ew', padx=(10, 0), pady=5)

        # Llenar el ComboBox con las habitaciones usando el mapa
        if self.rooms:
            room_combo['values'] = self.room_display_values
            room_combo.set("Seleccione una habitación")
        else:
            room_combo['values'] = ["No hay habitaciones disponibles"]
            room_combo.set("No hay habitaciones disponibles")

        # Configurar el grid para que se expanda
        room_frame.columnconfigure(1, weight=1)

                # === INFORMACIÓN DE CLIENTE ===
        client_frame = tk.LabelFrame(
            main_container,
            text="🙍 Selección de Cliente",
            font=('Arial', 12, 'bold'),
            bg='#f0f0f0',
            fg='#2c3e50',
            padx=15,
            pady=10
        )
        client_frame.pack(fill='x', pady=(0, 15))

        tk.Label(
            client_frame,
            text="Cliente:",
            bg='#f0f0f0',
            font=('Arial', 10)
        ).grid(row=0, column=0, sticky='w', pady=5)

        self.client_var = tk.StringVar()
        client_combo = ttk.Combobox(
            client_frame,
            textvariable=self.client_var,
            font=('Arial', 10),
            width=40,
            state='readonly'
        )
        client_combo.grid(row=0, column=1, sticky='ew', padx=(10, 0), pady=5)

        # 👉 Aquí ya usamos la lista generada en _build_indexes()
        if self.client_display_values:
            client_combo['values'] = self.client_display_values
            client_combo.set("Seleccione un cliente")
        else:
            client_combo['values'] = ["No hay clientes disponibles"]
            client_combo.set("No hay clientes disponibles")

        # Configurar el grid para que se expanda
        client_frame.columnconfigure(1, weight=1)
        # === FECHAS DE RESERVACIÓN ===
        dates_frame = tk.LabelFrame(main_container, 
                                   text="📅 Fechas de Reservación",
                                   font=('Arial', 12, 'bold'),
                                   bg='#f0f0f0', fg='#2c3e50',
                                   padx=15, pady=10)
        dates_frame.pack(fill='x', pady=(0, 15))
        
        # Año
        tk.Label(dates_frame, text="Año:", 
                bg='#f0f0f0', font=('Arial', 10, 'bold')).grid(row=0, column=0, sticky='w', pady=5)
        
        self.year_var = tk.IntVar(value=datetime.now().year)
        year_spin = tk.Spinbox(dates_frame, from_=2024, to=2030, 
                              textvariable=self.year_var, width=10,
                              font=('Arial', 10), state='readonly')
        year_spin.grid(row=0, column=1, sticky='w', padx=(10, 0), pady=5)
        
        # Separador visual
        separator = ttk.Separator(dates_frame, orient='horizontal')
        separator.grid(row=1, column=0, columnspan=4, sticky='ew', pady=10)
        
        # Fecha de llegada
        tk.Label(dates_frame, text="Fecha de Llegada:", 
                bg='#f0f0f0', font=('Arial', 10, 'bold')).grid(row=2, column=0, sticky='w', pady=5)
        
        arrival_frame = tk.Frame(dates_frame, bg='#f0f0f0')
        arrival_frame.grid(row=3, column=0, columnspan=2, sticky='w', pady=5)
        
        tk.Label(arrival_frame, text="Mes:", bg='#f0f0f0', font=('Arial', 9)).pack(side='left')
        
        self.month_arrive_var = tk.StringVar()
        month_arrive_combo = ttk.Combobox(arrival_frame, textvariable=self.month_arrive_var,
                                         width=15, font=('Arial', 9), state='readonly')
        month_arrive_combo['values'] = [f"{i:02d} - {calendar.month_name[i]}" for i in range(1, 13)]
        month_arrive_combo.pack(side='left', padx=(5, 10))
        month_arrive_combo.set(f"{datetime.now().month:02d} - {calendar.month_name[datetime.now().month]}")
        
        tk.Label(arrival_frame, text="Día:", bg='#f0f0f0', font=('Arial', 9)).pack(side='left')
        
        self.day_arrive_var = tk.IntVar(value=datetime.now().day)
        day_arrive_spin = tk.Spinbox(arrival_frame, from_=1, to=31,
                                    textvariable=self.day_arrive_var, 
                                    width=5, font=('Arial', 9), state='readonly')
        day_arrive_spin.pack(side='left', padx=(5, 0))
        
        # Fecha de salida
        tk.Label(dates_frame, text="Fecha de Salida:", 
                bg='#f0f0f0', font=('Arial', 10, 'bold')).grid(row=4, column=0, sticky='w', pady=(15, 5))
        
        departure_frame = tk.Frame(dates_frame, bg='#f0f0f0')
        departure_frame.grid(row=5, column=0, columnspan=2, sticky='w', pady=5)
        
        tk.Label(departure_frame, text="Mes:", bg='#f0f0f0', font=('Arial', 9)).pack(side='left')
        
        self.month_leave_var = tk.StringVar()
        month_leave_combo = ttk.Combobox(departure_frame, textvariable=self.month_leave_var,
                                        width=15, font=('Arial', 9), state='readonly')
        month_leave_combo['values'] = [f"{i:02d} - {calendar.month_name[i]}" for i in range(1, 13)]
        month_leave_combo.pack(side='left', padx=(5, 10))
        month_leave_combo.set(f"{datetime.now().month:02d} - {calendar.month_name[datetime.now().month]}")
        
        tk.Label(departure_frame, text="Día:", bg='#f0f0f0', font=('Arial', 9)).pack(side='left')
        
        self.day_leave_var = tk.IntVar(value=datetime.now().day + 1)
        day_leave_spin = tk.Spinbox(departure_frame, from_=1, to=31,
                                   textvariable=self.day_leave_var,
                                   width=5, font=('Arial', 9), state='readonly')
        day_leave_spin.pack(side='left', padx=(5, 0))
        
        # === RESUMEN DE COSTO ===
        cost_frame = tk.LabelFrame(main_container, 
                                  text="💰 Resumen de Costo",
                                  font=('Arial', 12, 'bold'),
                                  bg='#f0f0f0', fg='#2c3e50',
                                  padx=15, pady=10)
        cost_frame.pack(fill='x', pady=(0, 15))
        
        # Información de costo (placeholder)
        cost_info_frame = tk.Frame(cost_frame, bg='#f8f9fa', relief='sunken', bd=1)
        cost_info_frame.pack(fill='x', pady=5)
        
        self.cost_label = tk.Label(cost_info_frame, 
                                  text="Seleccione habitación y fechas para calcular costo",
                                  font=('Arial', 11), bg='#f8f9fa', fg='#666')
        self.cost_label.pack(pady=10)
        
      # === BOTONES DE ACCIÓN ===
        button_frame = tk.Frame(main_container, bg='#f0f0f0')
        button_frame.pack(fill='x', pady=10)  # menos padding para que se vea en pantallas pequeñas

        # Botón Crear Reservación
        create_btn = tk.Button(
            button_frame,
            text="✅ Crear Reservación",
            font=('Arial', 12, 'bold'),
            bg='#27ae60',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command= lambda: self.onPressButon("✅ Crear Reservación")

        )
        create_btn.pack(side='left', padx=10, pady=10)

        # Botón Limpiar Formulario
        clear_btn = tk.Button(
            button_frame,
            text="🔄 Limpiar",
            font=('Arial', 12, 'bold'),
            bg='#f39c12',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command= lambda: self.onPressButon("🔄 Limpiar")
        )
        clear_btn.pack(side='left', padx=10, pady=10)

        # Botón Cancelar
        cancel_btn = tk.Button(
            button_frame,
            text="❌ Cancelar",
            font=('Arial', 12, 'bold'),
            bg='#e74c3c',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command= lambda: self.onPressButon("❌ Cancelar")
        )
        cancel_btn.pack(side='left', padx=10, pady=10)

        # Botón Volver al Inicio
        back_btn = tk.Button(
            button_frame,
            text="🏠 Volver al Inicio",
            font=('Arial', 12, 'bold'),
            bg='#3498db',
            fg='white',
            padx=15,
            pady=8,
            cursor='hand2',
            relief='raised',
            bd=2,
            command=self.goBack
        )
        back_btn.pack(side='left', padx=10, pady=10)



    def _build_display_map(self, items, formatter):
        """
        Construye un mapa y lista de display para un conjunto de ítems.
        
        Args:
            items (list[dict]): lista de diccionarios
            formatter (callable): función que recibe un dict y devuelve un string
        
        Returns:
            tuple: (display_values, display_map)
        """
        display_values = []
        display_map = {}
        for item in items:
            display = formatter(item)
            display_values.append(display)
            display_map[display] = item
        return display_values, display_map
    

    def _build_indexes(self):
        # --- habitaciones ---
        self.room_display_values, self.room_display_map = self._build_display_map(
            self.rooms,
            lambda room: (
                f"Hab. {room.get('number', room.get('id', '?'))} - {room.get('type', 'N/A')}"
                + (f" - ${room['price']}/noche" if 'price' in room else "")
            )
        )

        # --- clientes ---
        self.client_display_values, self.client_display_map = self._build_display_map(
            self.clients,
            lambda client: (
                client.get('Nombre', client.get('nombre', f"Cliente {client.get('ID', '?')}"))
                + (f" - {client.get('Email', client.get('correo', ''))}" 
                + (f" - {client.get('Phone', client.get('teléfono', ''))}" if client.get('Phone') or client.get('teléfono') else "")
                if client.get('email') or client.get('correo') else "")
            )
        )

    def onPressButon(self, event):
        if event == "❌ Cancelar":
            self.root.destroy()

        elif event == "🔄 Limpiar":
            # Limpiar selección de habitación
            if self.rooms:
                self.room_var.set("Seleccione una habitación")
            else:
                self.room_var.set("No hay habitaciones disponibles")

            # Limpiar selección de cliente
            if self.clients:
                self.client_var.set("Seleccione un cliente")
            else:
                self.client_var.set("No hay clientes disponibles")

            # Resetear año al actual
            self.year_var.set(datetime.now().year)

            # Resetear mes y día de llegada
            self.month_arrive_var.set(f"{datetime.now().month:02d} - {calendar.month_name[datetime.now().month]}")
            self.day_arrive_var.set(datetime.now().day)

            self.month_leave_var.set(f"{datetime.now().month:02d} - {calendar.month_name[datetime.now().month]}")
            self.day_leave_var.set(datetime.now().day)

            # Resetear mes y día de salida
            next_day = datetime.now().day + 1
            if next_day > 28:  # Manejo básico para evitar días inválidos   
                next_day = 1

            #resetear mensaje de costo
            self.cost_label.config(text="Seleccione habitación y fechas para calcular costo", fg='#666')
        elif event == "🏠 Volver al Inicio":
            if self.goBack:
                self.goBack()   
        elif event == "✅ Crear Reservación":
            self.cost = calculateCost(
                month_arrive=int(self.month_arrive_var.get().split(" - ")[0]),
                month_leave=int(self.month_leave_var.get().split(" - ")[0]),
                day_arrive=self.day_arrive_var.get(),
                day_leave=self.day_leave_var.get(),
                price= self.room_display_map.get(self.room_var.get(), {}).get('price', 0)
            )

            try:
               
            
                reservation = createReservation(
                    habitacionId= self.room_display_map.get(self.room_var.get(), {}).get('id'),
                    clienteId= self.client_display_map.get(self.client_var.get(), {}).get('ID'),
                    year= self.year_var.get(),
                    monthArrive= int(self.month_arrive_var.get().split(" - ")[0]),
                    dayArrive= self.day_arrive_var.get(),
                    monthLeave= int(self.month_leave_var.get().split(" - ")[0]),
                    dayLeave= self.day_leave_var.get(),
                    cost= self.cost
                )
                print(reservation)
                if reservation == -1:
                    cost_text = f"❌ Error: La fecha de salida no puede ser anterior a la fecha de llegada."
                    self.cost_label.config(text= cost_text, fg='#e74c3c')
                elif reservation == -2:
                    cost_text = f"❌ Error: Todos los campos son obligatorios."
                    self.cost_label.config(text= cost_text, fg='#e74c3c')
                elif reservation == -3:
                    cost_text = f"❌ Error: La habitación no está disponible en las fechas seleccionadas."
                    self.cost_label.config(text= cost_text, fg='#e74c3c')
                else:
                    cost_text = f"✅ Reservación creada exitosamente. Costo Total Estimado: ${self.cost}"
                    self.cost_label.config(text= cost_text, fg='#27ae60')
            except Exception as e:
                    self.cost_label.config(text=f"Error al crear la reservación:", fg='#e74c3c')
                    print(f"Error details: {e}")