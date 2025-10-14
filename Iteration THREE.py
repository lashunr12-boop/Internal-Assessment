# ------------------------------------------
# Import tkinter and messagebox
# ------------------------------------------
# tkinter is used for the GUI (graphical user interface)
# messagebox is used to show pop-up messages for warnings, errors, and confirmations
import tkinter as tk
from tkinter import messagebox

# ------------------------------------------
# Global dictionary to store user accounts
# ------------------------------------------
# Each account stores username, password, points, and recycling history.
accounts = {}


# ------------------------------------------
# REWARD SYSTEM FUNCTIONS
# ------------------------------------------
# These functions manage user reward points on a per-account basis.

def add_points_to_account(username, pts):
    """Add a specified number of points to a user’s account."""
    accounts[username]["points"] += pts


def redeem_from_account(username, cost):
    """
    Redeem points from a user’s account if they have enough.
    Returns True if successful, False otherwise.
    """
    if accounts[username]["points"] >= cost:
        accounts[username]["points"] -= cost
        return True
    return False


# ------------------------------------------
# MAIN APPLICATION CLASS: CycleMateApp
# ------------------------------------------
# This class handles all GUI elements, user interactions,
# login management, and reward tracking.
class CycleMateApp:
    # A dictionary assigning recyclable materials and their point values
    MATERIALS = {
        "Plastic Bottle": 10,
        "Glass Bottle": 12,
        "Cardboard/Paper": 8,
        "Metal Can": 15
    }

    # Fixed number of points required to redeem a reward
    REDEEM_COST = 100

    def __init__(self, root):
        """Initialize the main window and set up variables."""
        self.root = root
        self.root.title("CycleMate - Iteration Three")   # Title of the window
        self.root.geometry("680x420")                    # Fixed window size
        self.current_user = None                         # Keeps track of logged-in user
        self.build_ui()                                  # Create the GUI layout

    # ------------------------------------------
    # FUNCTION: build_ui()
    # ------------------------------------------
    # Creates all visual elements such as buttons, labels, input fields, and listboxes.
    def build_ui(self):
        # ---- Top Frame (Login Section) ----
        top = tk.Frame(self.root, pady=6)
        top.pack(fill="x")

        # App title
        tk.Label(top, text="CYCLEMATE!", font=("Arial", 18, "bold")).grid(row=0, column=0, sticky="w")

        # Username input
        tk.Label(top, text="User:").grid(row=1, column=0, sticky="e")
        self.username_entry = tk.Entry(top, width=16)
        self.username_entry.grid(row=1, column=1, padx=6)

        # Password input (masked for privacy)
        tk.Label(top, text="Pass:").grid(row=1, column=2, sticky="e")
        self.password_entry = tk.Entry(top, show="*", width=16)
        self.password_entry.grid(row=1, column=3, padx=6)

        # Buttons for account management
        tk.Button(top, text="Login", command=self.login).grid(row=1, column=4, padx=6)
        tk.Button(top, text="Create Account", command=self.create_account).grid(row=1, column=5, padx=6)
        tk.Button(top, text="Logout", command=self.logout).grid(row=1, column=6, padx=6)

        # Display current user status (e.g., logged in / not logged in)
        self.status_var = tk.StringVar(value="Not logged in")
        tk.Label(top, textvariable=self.status_var, font=("Arial", 10)).grid(row=0, column=6, sticky="e", padx=6)

        # ---- Middle Frame (Recycling Features) ----
        mid = tk.Frame(self.root, pady=8)
        mid.pack(fill="x")

        # Material dropdown (OptionMenu)
        tk.Label(mid, text="Select Material:").grid(row=0, column=0, sticky="w")
        self.material_var = tk.StringVar(value=list(self.MATERIALS.keys())[0])
        tk.OptionMenu(mid, self.material_var, *self.MATERIALS.keys()).grid(row=1, column=0, sticky="w", padx=4)

        # Quantity entry
        tk.Label(mid, text="Quantity:").grid(row=0, column=1, sticky="w", padx=(12, 0))
        self.qty_entry = tk.Entry(mid, width=8)
        self.qty_entry.insert(0, "1")
        self.qty_entry.grid(row=1, column=1, sticky="w", padx=(12, 0))

        # Action buttons for logging recycling and redeeming points
        tk.Button(mid, text="Log Recycling", command=self.log_recycling).grid(row=1, column=2, padx=10)
        tk.Button(mid, text=f"Redeem {self.REDEEM_COST} pts", command=self.redeem_points).grid(row=1, column=3, padx=10)

        # ---- Bottom Left: Recycling History ----
        left = tk.Frame(self.root)
        left.pack(side="left", fill="both", expand=True, padx=8, pady=6)
        tk.Label(left, text="History", font=("Arial", 12, "bold")).pack(anchor="w")
        self.history_list = tk.Listbox(left, width=55, height=15)
        self.history_list.pack(side="left", fill="both", expand=True)

        # ---- Bottom Right: Quick Info ----
        right = tk.Frame(self.root, padx=8)
        right.pack(side="right", fill="y")
        tk.Label(right, text="Quick Info", font=("Arial", 12, "bold")).pack(anchor="n")
        self.points_label = tk.Label(right, text="Points: 0", font=("Arial", 11))
        self.points_label.pack(pady=6)
        self.entries_label = tk.Label(right, text="Entries: 0")
        self.entries_label.pack(pady=4)
        tk.Label(right, text="Tips: Use dropdown to avoid errors.").pack(pady=10)

    # ------------------------------------------
    # ACCOUNT FUNCTIONS
    # ------------------------------------------
    def create_account(self):
        """Creates a new account with username and password."""
        u = self.username_entry.get().strip()
        p = self.password_entry.get().strip()

        # Validate input fields
        if not u or not p:
            messagebox.showwarning("Create Account", "Enter username and password.")
            return

        # Prevent duplicate usernames
        if u in accounts:
            messagebox.showwarning("Create Account", "Username already exists.")
            return

        # Create and store account data
        accounts[u] = {"password": p, "points": 0, "history": []}
        messagebox.showinfo("Account", f"Account '{u}' created successfully!")

    def login(self):
        """Logs a user into the system."""
        u = self.username_entry.get().strip()
        p = self.password_entry.get().strip()

        # Ensure both fields are filled
        if not u or not p:
            messagebox.showwarning("Login", "Enter username and password.")
            return

        acct = accounts.get(u)
        if not acct or acct["password"] != p:
            messagebox.showerror("Login Failed", "Invalid username or password.")
            return

        self.current_user = u
        self.refresh_ui()
        messagebox.showinfo("Login", f"Welcome back, {u}!")

    def logout(self):
        """Logs the current user out."""
        if self.current_user:
            self.current_user = None
            self.refresh_ui()
            messagebox.showinfo("Logout", "You have been logged out.")
        else:
            messagebox.showinfo("Logout", "No user is currently logged in.")

    # ------------------------------------------
    # RECYCLING AND REDEEMING
    # ------------------------------------------
    def log_recycling(self):
        """Logs recycling activity and awards points."""
        if not self.current_user:
            messagebox.showwarning("Not Logged In", "Please log in to record recycling.")
            return

        # Validate quantity input
        try:
            qty = int(self.qty_entry.get().strip())
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Input Error", "Enter a positive integer for quantity.")
            return

        material = self.material_var.get()
        per = self.MATERIALS.get(material, 5)  # Default fallback points
        pts = per * qty

        # Update user account
        accounts[self.current_user]["points"] += pts
        entry = f"{qty} x {material} (+{pts} pts)"
        accounts[self.current_user]["history"].append(entry)

        # Display the new log
        self.history_list.insert(tk.END, f"{self.current_user}: {entry}")
        self.refresh_ui()

    def redeem_points(self):
        """Redeems reward points if the user has enough."""
        if not self.current_user:
            messagebox.showwarning("Not Logged In", "Please log in to redeem.")
            return

        if redeem_from_account(self.current_user, self.REDEEM_COST):
            messagebox.showinfo("Redeemed", f"You redeemed {self.REDEEM_COST} points!")
        else:
            messagebox.showinfo("Not Enough", f"You need {self.REDEEM_COST} points to redeem.")
        self.refresh_ui()

    # ------------------------------------------
    # REFRESH DISPLAY
    # ------------------------------------------
    def refresh_ui(self):
        """Updates all on-screen labels and information."""
        if not self.current_user:
            self.status_var.set("Not logged in")
            self.points_label.config(text="Points: 0")
            self.entries_label.config(text="Entries: 0")
            return

        # Show user-specific data
        u = self.current_user
        pts = accounts[u]["points"]
        entries = len(accounts[u]["history"])
        self.status_var.set(f"Logged in: {u}")
        self.points_label.config(text=f"Points: {pts}")
        self.entries_label.config(text=f"Entries: {entries}")


# ------------------------------------------
# RUNNING THE APP
# ------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = CycleMateApp(root)
    root.mainloop()
