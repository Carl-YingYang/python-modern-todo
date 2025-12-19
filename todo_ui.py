import customtkinter as ctk
from datetime import datetime
import random

# --- CONFIGURATION ---
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

# --- COLORS ---
COLOR_BG = "#0F0F0F"
COLOR_MENU = "#181818"
COLOR_CARD = "#222222"
COLOR_ACCENT = "#5E81F4"
COLOR_TEXT_MAIN = "#FFFFFF"
COLOR_TEXT_DIM = "#888888"

# Tag Colors
TAG_COLORS = {
    "Design": "#8E44AD",
    "Dev": "#2980B9",
    "Meeting": "#D35400",
    "Urgent": "#C0392B"
}


class TaskDashboard(ctk.CTk):
    def __init__(self):
        super().__init__()

        # 1. SETUP WINDOW
        self.title("Task Dashboard Pro")
        self.geometry("450x800")
        self.configure(fg_color=COLOR_BG)
        self.resizable(False, False)

        # 2. DATA MANAGEMENT (State)
        # We store data here, not just inside widgets
        self.tasks = []
        self.current_filter = "All"

        # 3. BUILD UI
        self.setup_ui()

    def setup_ui(self):
        """Initializes all UI components"""

        # --- HEADER SECTION ---
        self.frame_top = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_top.pack(fill="x", pady=(20, 10), padx=20)

        self.lbl_date = ctk.CTkLabel(self.frame_top, text=self.get_current_date(
        ), font=("Arial", 12, "bold"), text_color=COLOR_TEXT_DIM)
        self.lbl_date.pack(anchor="w")

        self.lbl_header = ctk.CTkLabel(self.frame_top, text="Active Tasks", font=(
            "Segoe UI", 32, "bold"), text_color="white")
        self.lbl_header.pack(anchor="w")

        # --- FILTER TABS ---
        self.frame_filter = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_filter.pack(fill="x", padx=20, pady=(0, 10))

        # We save buttons in a dict so we can highlight the active one
        self.filter_buttons = {}
        filters = ["All", "Pending", "Done"]

        for f_name in filters:
            btn = ctk.CTkButton(
                self.frame_filter,
                text=f_name,
                width=70,
                height=24,
                corner_radius=12,
                fg_color="#333",  # Default inactive color
                font=("Arial", 11, "bold"),
                command=lambda f=f_name: self.apply_filter(f)
            )
            btn.pack(side="left", padx=(0, 5))
            self.filter_buttons[f_name] = btn

        # Highlight 'All' by default
        self.filter_buttons["All"].configure(
            fg_color="white", text_color="black")

        # --- SCROLLABLE AREA ---
        self.scroll_frame = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            scrollbar_button_color="#333",
            scrollbar_button_hover_color="#444"
        )
        self.scroll_frame.pack(fill="both", expand=True, padx=10, pady=10)

        # --- INPUT AREA (Floating) ---
        self.frame_input = ctk.CTkFrame(
            self, fg_color=COLOR_MENU, height=80, corner_radius=20)
        self.frame_input.pack(fill="x", side="bottom", padx=20, pady=20)

        self.entry_task = ctk.CTkEntry(
            self.frame_input,
            placeholder_text="Add a new task...",
            height=50,
            font=("Segoe UI", 15),
            border_width=0,
            fg_color="#2A2A2A",
            text_color="white"
        )
        self.entry_task.pack(side="left", fill="x",
                             expand=True, padx=(20, 10), pady=15)
        self.entry_task.bind("<Return>", lambda event: self.add_task())

        self.btn_add = ctk.CTkButton(
            self.frame_input,
            text="+",
            width=50,
            height=50,
            corner_radius=15,
            font=("Arial", 28),
            fg_color=COLOR_ACCENT,
            hover_color="#4b6cb7",
            command=self.add_task
        )
        self.btn_add.pack(side="right", padx=(0, 20), pady=15)

    # --- LOGIC METHODS ---

    def get_current_date(self):
        return datetime.now().strftime("%B %d, %Y")

    def add_task(self):
        text = self.entry_task.get().strip()
        if not text:
            return

        # Create Task Data Object
        tag_name = random.choice(list(TAG_COLORS.keys()))
        new_task = {
            "id": len(self.tasks) + 1,  # Simple ID
            "text": text,
            "tag": tag_name,
            "color": TAG_COLORS[tag_name],
            "status": "Pending"
        }

        self.tasks.append(new_task)
        self.entry_task.delete(0, "end")
        self.refresh_ui()  # Redraw the list

    def mark_done(self, task):
        # Update state
        task["status"] = "Done"
        self.refresh_ui()

    def delete_task(self, task):
        # Remove from list
        self.tasks.remove(task)
        self.refresh_ui()

    def apply_filter(self, filter_name):
        self.current_filter = filter_name

        # Update Button Styles visually
        for name, btn in self.filter_buttons.items():
            if name == filter_name:
                btn.configure(fg_color="white", text_color="black")
            else:
                btn.configure(fg_color="#333", text_color="#AAA")

        self.refresh_ui()

    def refresh_ui(self):
        """Clears the list and redraws based on data and filters"""
        # 1. Clear existing widgets
        for widget in self.scroll_frame.winfo_children():
            widget.destroy()

        # 2. Filter Data
        filtered_tasks = []
        if self.current_filter == "All":
            filtered_tasks = self.tasks
        else:
            filtered_tasks = [
                t for t in self.tasks if t["status"] == self.current_filter]

        # 3. Draw Widgets
        for task in reversed(filtered_tasks):  # Newest first
            self.create_task_card(task)

    def create_task_card(self, task):
        """Draws a single task card inside the scroll frame"""
        card = ctk.CTkFrame(
            self.scroll_frame,
            fg_color=COLOR_CARD,
            corner_radius=15,
            border_width=1,
            border_color="#333"
        )
        card.pack(fill="x", pady=5, padx=5)

        # Header: Tag
        header = ctk.CTkFrame(card, fg_color="transparent", height=20)
        header.pack(fill="x", padx=15, pady=(15, 5))

        lbl_tag = ctk.CTkButton(
            header,
            text=task["tag"],
            font=("Arial", 10, "bold"),
            height=20,
            width=60,
            fg_color=task["color"],
            hover_color=task["color"],
            corner_radius=10,
            state="disabled",
            text_color="white"
        )
        lbl_tag.pack(side="left")

        # Body: Text
        lbl_text = ctk.CTkLabel(
            card,
            text=task["text"],
            font=("Segoe UI", 16, "bold"),
            text_color=COLOR_TEXT_MAIN if task["status"] == "Pending" else COLOR_TEXT_DIM,
            anchor="w",
            wraplength=320
        )
        lbl_text.pack(fill="x", padx=15, pady=(5, 5))

        # Strikethrough effect simulation if Done (Dim color + visual cue)
        if task["status"] == "Done":
            lbl_tag.configure(fg_color="#444")  # Gray out tag

        # Footer: Actions
        footer = ctk.CTkFrame(card, fg_color="transparent")
        footer.pack(fill="x", padx=15, pady=(0, 15))

        # Delete Button
        btn_del = ctk.CTkButton(
            footer,
            text="DEL",
            width=50,
            height=24,
            fg_color="#333",
            hover_color="#C0392B",
            font=("Arial", 10, "bold"),
            command=lambda t=task: self.delete_task(t)
        )
        btn_del.pack(side="right")

        # Done Button (Only show if Pending)
        if task["status"] == "Pending":
            btn_done = ctk.CTkButton(
                footer,
                text="DONE",
                width=50,
                height=24,
                fg_color="#333",
                hover_color=COLOR_ACCENT,
                font=("Arial", 10, "bold"),
                command=lambda t=task: self.mark_done(t)
            )
            btn_done.pack(side="right", padx=(0, 10))
        else:
            # Show "Completed" label if done
            lbl_done = ctk.CTkLabel(
                footer, text="✓ Completed", text_color=COLOR_TEXT_DIM, font=("Arial", 12))
            lbl_done.pack(side="left")


# --- MAIN EXECUTION ---
if __name__ == "__main__":
    app = TaskDashboard()
    app.mainloop()
