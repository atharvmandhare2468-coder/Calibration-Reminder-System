import customtkinter as ctk

from database import save_snooze
from details_window import DetailsWindow


class SummaryWindow:

    def __init__(self, upcoming, overdue):

        self.upcoming = upcoming
        self.overdue = overdue

        self.root = ctk.CTk()

        self.root.title(
            "Calibration Reminder System"
        )

        self.root.geometry("500x300")

        self.create_ui()

        self.root.mainloop()

    def create_ui(self):

        title = ctk.CTkLabel(
            self.root,
            text="Calibration Reminder System",
            font=("Arial", 22, "bold")
        )

        title.pack(pady=20)

        upcoming_label = ctk.CTkLabel(
            self.root,
            text=f"Upcoming Equipment : {len(self.upcoming)}",
            font=("Arial", 16)
        )

        upcoming_label.pack(pady=10)

        overdue_label = ctk.CTkLabel(
            self.root,
            text=f"Overdue Equipment : {len(self.overdue)}",
            font=("Arial", 16)
        )

        overdue_label.pack(pady=10)

        view_upcoming = ctk.CTkButton(
            self.root,
            text="View Upcoming",
            command=self.open_upcoming
        )

        view_upcoming.pack(pady=5)

        view_overdue = ctk.CTkButton(
            self.root,
            text="View Overdue",
            command=self.open_overdue
        )

        view_overdue.pack(pady=5)

        button_frame = ctk.CTkFrame(
            self.root
        )

        button_frame.pack(pady=20)

        snooze_button = ctk.CTkButton(
            button_frame,
            text="Snooze Until Tomorrow",
            command=self.snooze
        )

        snooze_button.pack(
            side="left",
            padx=10
        )

        close_button = ctk.CTkButton(
            button_frame,
            text="Close",
            command=self.root.destroy
        )

        close_button.pack(
            side="left",
            padx=10
        )

    def open_upcoming(self):
        DetailsWindow(
            "Upcoming Equipment",
            self.upcoming
        )

    def open_overdue(self):
        DetailsWindow(
            "Overdue Equipment",
            self.overdue
        )

    def snooze(self):

        save_snooze()

        self.root.destroy()