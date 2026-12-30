
import tkinter as tk
from tkinter import messagebox, ttk
import requests
import customtkinter as ctk


API_URL = "http://127.0.0.1:8000"

class WaveNetDestop(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("WAVENET | ISP Management System")
        self.geometry("1250x780")
        self.minsize(1050, 650)

        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.current_page = None

        self.create_layout()
        self.show_dashboard()


    def api_request(self, method, endpoint, data=None, params=None):

        try:
            response = requests.request(
                method=method,
                url=f"{API_URL}{endpoint}",
                params=params,
                json=data,
                timeout=10

            )

            response.raise_for_status()

            if response.content:
                return response.json()

            return {}

        except requests.exceptions.ConnectionError:
            messagebox.showerror(
                "Connection Error",
                "WAVENET backend is not running.\n\n"
                "Start the FastAPI server first"
            )

        except requests.exceptions.HTTPError:
            try:
                detail = response.json()

            except ValueError:
                detail = response.text

            messagebox.showerror(
                "API Error",
                str(detail)
            )

        except requests.exceptions.RequestException as error:
            messagebox.showerror(
                "Request Error",
                str(error)
            )

        return None

    def create_layout(self):

        self.sidebar = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )

        self.sidebar.pack(
            side="left",
            fill="y"
        )

        self.sidebar.pack_propagate(False)

        ctk.CTkLabel(
            self.sidebar,
            text="WAVENET",
            font=("Arial", 27, "bold")
        ).pack(pady=(30, 5))

        ctk.CTkLabel(
            self.sidebar,
            text="ISP MANAGEMENT",
            font=("Arial", 11)
        ).pack(pady=(0, 30))

        navigation = [
            ("Dashboard", self.show_dashboard),
            ("Customers", self.show_customers),
            ("Internet Plans", self.show_plans),
            ("Subscriptions", self.show_subscriptions),
            ("Payments", self.show_payments),
            ("Routers", self.show_routers),
            ("Network Simulator", self.show_network),
        ]

        for label, command in navigation:

            ctk.CTkButton(
                self.sidebar,
                text=label,
                height=42,
                anchor="w",
                command=command
            ).pack(
                fill="x",
                padx=15,
                pady=5
            )

        self.main_area = ctk.CTkFrame(
            self,
            corner_radius=0
        )

        self.main_area.pack(
            side="right",
            fill="both",
            expand=True
        )

        self.header = ctk.CTkFrame(
            self.main_area,
            height=70
        )

        self.header.pack(
            fill="x",
            padx="20",
            pady="15"

        )

        self.page_title = ctk.CTkLabel(
            self.header,
            text="Dashboard",
            font=("Arial", 24, "bold")
        )

        self.page_title.pack(
            side="left",
            padx=15,
            pady=15
        )

        self.content = ctk.CTkFrame(
            self.main_area,
            fg_color="transparent"
        )

        self.content.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

    def clear_content(self, title):

        self.page_title.configure(text=title)

        for widget in self.content.winfo_children():
            widget.destroy()


    def show_dashboard(self):

        self.clear_content("Business Dashboard")

        data = self.api_request("GET", "/api/dashboard")

        if data is None:
            return

        cards = ctk.CTkFrame(
            self.content,
            fg_color="transparent"
        )

        cards.pack(fill="x", pady=15)

        metrics = [
            ("Total Customers", data.get("total_customers", 0)),
            ("Active Customers", data.get("active_customers", 0)),
            ("Active subscriptions", data.get("active_subscriptions", 0)),
            ("Online Routers", data.get("online_routers", 0)),
            ("Total Routers", data.get("total_routers", 0)),
            ("Monthly Revenue", f"Ksh {data.get('monthly_revenue', 0)}")
        ]

        for index, (label, value) in enumerate(metrics):

            card = ctk.CTkFrame(
                cards,
                width=230,
                height=125
            )

            card.grid(
                row=index // 3,
                column=index % 3,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            ctk.CTkLabel(
                card,
                text=label,
                font=("Arial", 13)
            ).pack(pady=(20, 5))

            ctk.CTkLabel(
                card,
                text=str(value),
                font=("Arial", 25, "bold")
            ).pack()

        for column in range(3):
            cards.grid_columnconfigure(column, weight=1)

        ctk.CTkButton(
            self.content,
            text="Refresh Dashboard",
            command=self.show_dashboard
        ).pack(pady=20)


    def create_table(self, columns, rows):

        frame = ctk.CTkFrame(self.content)
        frame.pack(fill="both", expand=True, pady=10)

        table = ttk.Treeview(
            frame,
            columns=columns,
            show="headings"
        )

        for column in columns:

            table.heading(column, text=column.replace("_", " ").title())

            table.column(
                column,
                width=140,
                anchor="center"
            )

        scrollbar = ttk.Scrollbar(
            frame,
            orient="vertical",
            command=table.yview
        )

        table.configure(yscrollcommand=scrollbar.set)

        table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(side="right", fill="y")

        for row in rows:

            table.insert(
                "",
                "end",
                values=[
                    row.get(column, "")
                    for column in columns
                ]
            )

        return table

    def show_customers(self):

        self.clear_content("Customer Management")
        
        toolbar = ctk.CTkFrame(self.content)
        toolbar.pack(fill="x", pady=10)

        ctk.CTkButton(
            toolbar,
            text="Register Customer",
            command=self.register_customer_window
           
          
        ).pack(side="left", padx=10, pady=10) 

        ctk.CTkButton(
            toolbar,
            text="Refresh",
            command=self.show_customers
        ).pack(side="left", padx=10)

        rows = self.api_request(
            "GET",
            "/api/customers"
        )

        if rows is not None:

            columns = (
                "id",
                "customer_code",
                "full_name",
                "email",
                "phone",
                "status"
            )

            self.create_table(
                columns,
                rows
            )

    def register_customer_window(self):

        window = ctk.CTkToplevel(self)
        window.title("Register Customer")
        window.geometry("430x480")
        window.grab_set()

        fields = {}

        for label in [
            "Full Name",
            "Email",
            "Phone",
            "Service Address"
        ]:
            ctk.CTkLabel(
                window,
                text=label
            ).pack(pady=(12, 2))

            entry = ctk.CTkEntry(
                window,
                width=330
            )

            entry.pack()

            fields[label] = entry

        def save():

            payload = {
                "full_name": fields["Full Name"].get(),
                "email": fields["Email"].get() or None,
                "phone": fields["Phone"].get(),
                "service_address": fields["Service Address"].get()

            }

            result = self.api_request(
                "POST",
                "/api/customers",
                payload
            )

            if result is not None:
                messagebox.showinfo(
                    "Success",
                    "Customer registered successfully."
                )

                window.destroy()
                self.show_customers()

        ctk.CTkButton(
            window,
            text="Save Customer",
            command=save
        ).pack(pady=25)

    def show_plans(self):
        self.clear_content("Internet Plan Management")

        toolbar = ctk.CTkFrame(self.content)
        toolbar.pack(fill="x", pady=10)

        ctk.CTkButton(
            toolbar,
            text="Create Plan",
            command=self.create_plan_window
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            toolbar,
            text="Refresh",
            command=self.show_plans
        ).pack(side="left", padx=10)

        rows = self.api_request("GET", "/api/plans")

        if rows is not None:

            self.create_table(
                (
                    "id",
                    "name",
                    "download_mbps",
                    "upload_mbps",
                    "monthly_price",
                    "is_active"
                ),
                rows
            )

    def create_plan_window(self):

        window = ctk.CTkToplevel(self)
        window.title("Create Internet Plan")
        window.geometry("430x520")
        window.grab_set()

        fields = {}

        for label in [
            "Plan Name",
            "Download Speed Mbps",
            "Upload Speed Mbps",
            "Monthly Price KSh",
            "Data Cap GB (optional)"
        ]:

            ctk.CTkLabel(
                window,
                text=label
            ).pack(pady=(12, 2))

            entry = ctk.CTkEntry(
                window,
                width=330
            )

            entry.pack()

            fields[label] = entry


        def save():

            try:

                payload = {
                    "name": fields["Plan Name"].get(),
                    "download_mbps": float(
                        fields["Download Speed Mbps"].get()
                    ),

                    "upload_mbps": float(
                        fields["Upload Speed Mbps"].get()
                    ),

                    "monthly_price": float(
                        fields["Monthly Price KSh"].get()
                    ),

                    "data_cap_gb": (
                        float(fields["Data Cap GB"].get())
                        if fields["Data Cap GB (optional)"].get()
                        else None
                    )
                }
            except ValueError:

                messagebox.showerror(
                    "Invalid Input",
                    "Enter valid numeric values."
                )

                return

            result = self.api_request(
                "POST",
                "/api/plans",
                payload
            )

            if result is not None:
                messagebox.showinfo(
                    "Success",
                    "Internet plan created"
                )

                window.destroy()
                self.show_plans()

        ctk.CTkButton(
            window,
            text="Save Plan",
            command=save
        ).pack(pady=25)



    def show_subscriptions(self):

        self.clear_content("Subscription Management")

        toolbar = ctk.CTkFrame(self.content)
        toolbar.pack(fill="x", pady=10)

        ctk.CTkButton(
            toolbar,
            text="Create Subscription",
            command=self.create_subscription_window
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            toolbar,
            text="Refresh",
            command=self.show_subscriptions
        ).pack(side="left", padx=10)

        rows = self.api_request(
            "GET",
            "/api/subscriptions"
        )

        if rows is not None:

            if rows:
                self.create_table(
                    (
                        "id",
                        "customer_id",
                        "full_name",
                        "plan_id",
                        "plan_name"
                        "start_date",
                        "end_date",
                        "status"

                    ),
                    rows
                )

            else:
                ctk.CTkLabel(
                    self.content,
                    text="No Subscriptions found."
                ).pack(pady=30)



    def create_subscription_window(self):

        window = ctk.CTkToplevel(self)
        window.title("Create Subscription")
        window.geometry("430x330")
        window.grab_set()

        fields = {}

        for label in [
            "Customer ID",
            "Plan ID",
            "Duration in days"

        ]:
            ctk.CTkLabel(
                window,
                text=label
            ).pack(pady=(12, 2))

            entry = ctk.CTkEntry(
                window,
                width=300

            )

            entry.pack()

            fields[label] = entry

        fields["Duration in days"].insert(0, "30")


        def save():

            try:

                payload = {
                    "customer_id": int(fields["Customer ID"].get()),
                    "plan_id": int(fields["Plan ID"].get()),
                    "duration_days": int(fields["Duration in days"].get())
                }

            except ValueError:

                messagebox.showerror(
                    "Invalid Input",
                    "Customer ID, Plan ID and duration must be numbers."
                )

                return

            result = self.api_request(
                "POST",
                "/api/subscriptions",
                params=payload
            )

            if result is not None:

                messagebox.showinfo(
                    "Success",
                    "Subscription created."
                )

                window.destroy()
                self.show_subscriptions()

        ctk.CTkButton(
            window,
            text="Create Subscription",
            command=save
        ).pack(pady=25)


    def show_payments(self):

        self.clear_content("Payment Management")

        toolbar = ctk.CTkFrame(self.content)
        toolbar.pack(fill="x", pady=10)

        ctk.CTkButton(
            toolbar,
            text="Record Simulated Payment",
            command=self.payment_window
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            toolbar,
            text="Refresh",
            command=self.show_payments
        ).pack(side="left", padx=10)

        rows = self.api_request(
            "GET",
            "/api/payments"
        )

        if rows is not None:

            if rows:
                self.create_table(
                    (
                        "id",
                        "customer_id",
                        "amount",
                        "payment_method",
                        "status",
                        "reference"
                    ),
                    rows
                )
            else:

                ctk.CTkLabel(
                    self.content,
                    text="No payment records found."
                ).pack(pady=30)

    def payment_window(self):

        window = ctk.CTkToplevel(self)
        window.title("Record Payment")
        window.geometry("420x480")
        window.minsize(420, 480)
        window.grab_set()

        ctk.CTkLabel(
            window,
            text="Customer ID"
        ).pack(pady=(15, 2))

        customer_entry = ctk.CTkEntry(window, width=300)
        customer_entry.pack()

        ctk.CTkLabel(
            window,
            text="Amount (KSh)"
        ).pack(pady=(15, 2))


        amount_entry = ctk.CTkEntry(window, width=300)
        amount_entry.pack()

        ctk.CTkLabel(
            window,
            text="Payment Method"
        ).pack(pady=(15, 2))


        method = ctk.CTkOptionMenu(
            window,
            values=["SIMULATED_MPESA", "CASH", "BANK"],
            width=300
        )

        method.set("SIMULATED_MPESA")
        method.pack(pady=5)

        

        def save():

            try:

                payload = {
                    "customer_id": int(customer_entry.get()),
                    "amount": float(amount_entry.get()),
                    "method": method.get()
                }

            except ValueError:

                messagebox.showerror(
                    "Invalid Input",
                    "Enter a valid customer ID and amount."
                )

                return

            result = self.api_request(
                "POST",
                "/api/payments/simulate",
                params=payload

            )

            if result is not None:

                messagebox.showinfo(
                    "Payment",
                    "Payment recorded by the simulator."
                )

                window.destroy()
                self.show_payments()

        ctk.CTkButton(
            window,
            text="Record Payment",
            command=save
        ).pack(pady=25)



    def show_routers(self):
        self.clear_content("Router Management")

        toolbar = ctk.CTkFrame(self.content)
        toolbar.pack(fill="x", pady=10)

        ctk.CTkButton(
            toolbar,
            text="Register Router",
            command=self.router_window
        ).pack(side="left", padx=10, pady=10)

        ctk.CTkButton(
            toolbar,
            text="Refresh",
            command=self.show_routers
        ).pack(side="left", padx=10)

        rows = self.api_request(
            "GET",
            "/api/routers"
        )
        if rows is None:
            return

        if rows:
            self.create_table(
                (
                    "id",
                    "name",
                    "ip_address",
                    "location",
                    "status"
                ),
                rows
            )
        else:

            ctk.CTkLabel(
                self.content,
                text="No routers registered."
            ).pack(pady=30)

    def router_window(self):

        window = ctk.CTkToplevel(self)
        window.title("Register Router")
        window.geometry("420x380")
        window.grab_set()


        fields = {}

        for label in [
            "Router Name",
            "IP Address",
            "Location"
        ]:
            ctk.CTkLabel(
                window,
                text=label
            ).pack(pady=(15, 2))

            entry = ctk.CTkEntry(
                window,
                width=300
            )

            entry.pack()

            fields[label] = entry

        def save():


            payload = {
                "router_name": fields["Router Name"].get(),
                "site": fields["Location"].get(),
                "management_ip": fields["IP Address"].get()
            }

            result = self.api_request(
                "POST",
                "/api/routers",
                params=payload
            )

            if result is not None:

                messagebox.showinfo(
                    "Success",
                    "Router registered successfully"
                )

                window.destroy()
                self.show_routers()

        ctk.CTkButton(
            window,
            text="Register Router",
            command=save
        ).pack(pady=25)



    def show_network(self):

        self.clear_content("Network Simulator")

        ctk.CTkLabel(
            self.content,
            text="Simulate router activity and network events.",
            font=("Arial", 16)
        ).pack(pady=30)

        result_label = ctk.CTkLabel(
            self.content,
            text="No simulation has been run yet."
        )

        result_label.pack(pady=20)


    def show_network(self):

        self.clear_content("Network Simulator")

        ctk.CTkLabel(
            self.content,
            text="Simulate router activity and network events.",
            font=("Arial", 16)
        ).pack(pady=30)

        result_label = ctk.CTkLabel(
            self.content,
            text="No simulation has been run yet."
        )

        result_label.pack(pady=20)

        def run_simulation():

            result = self.api_request(
                "POST",
                "/api/simulator/network"
            )

            if result is not None:

                result_label.configure(
                    text=str(result)
                )

        ctk.CTkButton(
            self.content,
            text="Run Network Simulation",
            command=run_simulation,
            width=220,
            height=45
        ).pack(pady=15)
if __name__ == "__main__":

    app = WaveNetDestop()
    app.mainloop()


