import customtkinter as ctk
from database import save_snooze
from equipment_details_window import EquipmentDetailsWindow


class DetailsWindow:

    def __init__(self, title, records):

        self.title_text = title
        self.records = records

        ctk.set_appearance_mode("light")

        self.root = ctk.CTk()

        self.root.title("Calibration Reminder System")

        self.root.geometry("700x320")

        self.create_ui()

        self.root.mainloop()

    def create_ui(self):

        title = ctk.CTkLabel(
            self.root,
            text="Calibration Reminder System",
            font=("Arial", 24, "bold")
        )

        title.pack(pady=20)

        scroll_frame = ctk.CTkScrollableFrame(
            self.root,
            width=650,
            height=180
        )

        scroll_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )

        # =========================
        # TITLE
        # =========================

        section_title = ctk.CTkLabel(
            scroll_frame,
            text=self.title_text,
            font=("Arial", 18, "bold")
        )

        section_title.pack(pady=10)

        count_label = ctk.CTkLabel(
            scroll_frame,
            text=f"Total Records : {len(self.records)}",
            font=("Arial", 14)
        )

        count_label.pack(pady=5)

        # =========================
        # TABLE
        # =========================

        if self.records:

            table_frame = ctk.CTkFrame(scroll_frame)
            table_frame.pack(fill="x", padx=20, pady=10)

            ctk.CTkLabel(
                table_frame,
                text="Equipment Name",
                font=("Arial", 12, "bold"),
                width=250
            ).grid(row=0, column=0, padx=10, pady=5)

            ctk.CTkLabel(
                table_frame,
                text="Lab Name",
                font=("Arial", 12, "bold"),
                width=200
            ).grid(row=0, column=1, padx=10, pady=5)

            ctk.CTkLabel(
                table_frame,
                text="Due Date",
                font=("Arial", 12, "bold"),
                width=120
            ).grid(row=0, column=2, padx=10, pady=5)

            if self.title_text == "Overdue Equipment":

                ctk.CTkLabel(
                    table_frame,
                    text="Overdue Days",
                    font=("Arial", 12, "bold"),
                    width=120
                ).grid(row=0, column=3, padx=10, pady=5)

            else:

                ctk.CTkLabel(
                    table_frame,
                    text="Days Left",
                    font=("Arial", 12, "bold"),
                    width=120
                ).grid(row=0, column=3, padx=10, pady=5)

            for i, item in enumerate(self.records, start=1):

                ctk.CTkButton(
                    table_frame,
                    text=item["equipment_name"],
                    width=250,
                    command=lambda x=item: self.show_details(x)
                ).grid(row=i, column=0, padx=10, pady=5)

                ctk.CTkLabel(
                    table_frame,
                    text=item["lab_name"],
                    width=200
                ).grid(row=i, column=1, padx=10, pady=5)

                ctk.CTkLabel(
                    table_frame,
                    text=str(item["due_date"]),
                    width=120
                ).grid(row=i, column=2, padx=10, pady=5)

                value = (
                    abs(item["days_left"])
                    if self.title_text == "Overdue Equipment"
                    else item["days_left"]
                )

                ctk.CTkLabel(
                    table_frame,
                    text=str(value),
                    width=120
                ).grid(row=i, column=3, padx=10, pady=5)

        else:

            ctk.CTkLabel(
                scroll_frame,
                text="No Records Found"
            ).pack(pady=20)

        # =========================
        # BUTTONS
        # =========================

        button_frame = ctk.CTkFrame(self.root)
        button_frame.pack(pady=20)

        snooze_button = ctk.CTkButton(
            button_frame,
            text="Snooze Until Tomorrow",
            command=self.snooze,
            width=180,
            height=35
        )

        snooze_button.pack(
            side="left",
            padx=10
        )

        close_button = ctk.CTkButton(
            button_frame,
            text="Close",
            command=self.root.destroy,
            width=180,
            height=35
        )

        close_button.pack(
            side="left",
            padx=10
        )

    def snooze(self):

        save_snooze()

        self.root.destroy()

    def show_details(self, equipment):

        EquipmentDetailsWindow(equipment)