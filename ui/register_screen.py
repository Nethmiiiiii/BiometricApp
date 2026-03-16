import customtkinter as ctk
from auth_engine import register_user

class RegisterScreen:
    def __init__(self, username, parent_window):
        self.username = username
        self.parent = parent_window
        if not self.username:
            self.parent.status_label.configure(
                text="⚠️  Please enter a username first",
                text_color="orange")
            return
        self.open_register_window()

    def open_register_window(self):
        win = ctk.CTkToplevel(self.parent)
        win.title("➕ Register Face")
        win.geometry("400x300")

        ctk.CTkLabel(win, text=f"Registering: {self.username}",
                     font=ctk.CTkFont(size=18, weight="bold")).pack(pady=20)

        status_label = ctk.CTkLabel(win, text="", font=ctk.CTkFont(size=14))
        status_label.pack(pady=10)

        def start_registration():
            status_label.configure(text="📸 Capturing 3 face samples...", text_color="cyan")
            win.update()
            ok, result = register_user(self.username)
            if ok:
                status_label.configure(
                    text=f"✅  {self.username} registered!",
                    text_color="#00d26a")
                self.parent.status_label.configure(
                    text=f"✅  {self.username} registered with 3 samples!",
                    text_color="#00d26a")
            elif result == "duplicate":
                status_label.configure(
                    text="⚠️  Username already exists",
                    text_color="orange")
                self.parent.status_label.configure(
                    text="⚠️  Username already exists",
                    text_color="orange")
            else:
                status_label.configure(
                    text="❌  Face capture incomplete",
                    text_color="#ff4b4b")
                self.parent.status_label.configure(
                    text="❌  Face capture incomplete",
                    text_color="#ff4b4b")
            win.after(2000, win.destroy)

        ctk.CTkButton(win, text="Start Registration", command=start_registration).pack(pady=20)