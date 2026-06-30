import customtkinter as ctk


class EquipmentDetailsWindow:

    def __init__(self, equipment):

        self.equipment = equipment

        self.root = ctk.CTkToplevel()

        self.root.lift()
        self.root.focus_force()

        self.root.attributes("-topmost", True)
        self.root.after(
            500,
            lambda: self.root.attributes("-topmost", False)
        )

        self.root.title("Equipment Details")

        self.root.geometry("600x500")

        self.create_ui()

    def create_ui(self):

        fields = [

            ("Equipment ID", self.equipment["equipment_id"]),
            ("Lab Name", self.equipment["lab_name"]),
            ("Equipment Name", self.equipment["equipment_name"]),
            ("Model Name", self.equipment["model_name"]),
            ("Equipment No", self.equipment["equipment_no"]),
            ("Qty", self.equipment["qty"]),
            ("Range", self.equipment["range"]),
            ("Accuracy", self.equipment["accuracy"]),
            ("Certificate No", self.equipment["certificate_no"]),
            ("Calibration Date", self.equipment["calibration_date"]),
            ("Due Date", self.equipment["due_date"]),
            ("Calibration By", self.equipment["calibration_by"])

        ]

        for label, value in fields:

            row = ctk.CTkLabel(
                self.root,
                text=f"{label}: {value}",
                anchor="w"
            )

            row.pack(
                fill="x",
                padx=20,
                pady=5
            )