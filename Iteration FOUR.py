# ------------------------------------------
# Import tkinter and messagebox
# ------------------------------------------
# tkinter is used to build the GUI (Graphical User Interface)
# messagebox allows us to show alert or information pop-ups
import tkinter as tk
from tkinter import messagebox


# ------------------------------------------
# Data file and global dictionary
# ------------------------------------------
# This text file will store all user account data between app runs
DATA_FILE = "accounts.txt"

# Global dictionary structure to hold user data temporarily in memory
# Example:
# accounts = {
#     "John": {"password": "abc123", "points": 120, "history": ["Plastic,3,30", "Glass,2,24"]}
# }
accounts = {}


# ==========================================
# DATA HANDLING FUNCTIONS
# ==========================================

def load_accounts():
    """
    Load existing account data from the text file (accounts.txt) 
    into the 'accounts' dictionary.
    This function runs when the program starts.
    """
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            for line in f:
                # Each line format: username|password|points|history
                parts = line.strip().split("|")
                if len(parts) < 3:
                    continue  # skip lines that don’t have enough data
                username, password, points = parts[:3]
                try:
                    points = int(points)
                except ValueError:
                    points = 0  # default to 0 if conversion fails
                # Split the history string back into a list
                history = parts[3].split(";;;") if len(parts) > 3 and parts[3] else []
                accounts[username] = {"password": password, "points": points, "history": history}
    except FileNotFoundError:
        # If file doesn't exist yet, start with an empty dictionary
        return


def save_accounts():
    """
    Save all current accounts from the dictionary back into the text file.
    Runs every time points, history, or passwords are updated.
    """
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        for user, info in accounts.items():
            # Convert the history list into one string separated by ;;;
            hist_str = ";;;".join(info.get("history", []))
            f.write(f"{user}|{info['password']}|{info['points']}|{hist_str}\n")


def add_points(username, pts):
    """Add a given number of recycling points to the user’s total and save."""
    if username in accounts:
        accounts[username]["points"] += pts
        save_accounts()


def redeem_points(username, cost):
    """Deduct points for a reward if the user has enough."""
    if username in accounts and accounts[username]["points"] >= cost:
        accounts[username]["points"] -= cost
        save_accounts()
        return True
    return False


def add_history_entry(username, material, qty, pts):
    """Record a recycling action (material, quantity, points) into the user’s history."""
    if username in accounts:
        entry = f"{material},{qty},{pts}"
        accounts[username]["history"].append(entry)
        save_accounts()


# ==========================================
# MAIN APPLICATION CLASS
# ==========================================
class CycleMateApp:
    """
    Main GUI class that handles layout, interactions, 
    account management, and recycling functions.
    """

    # Points per material recycled
    MATERIALS = {
        "Plastic Bottle": 10,
        "Glass Bottle": 12,
        "Cardboard / Paper": 8,
        "Metal Can": 15
    }

    # Required points to redeem a reward
    REDEEM_COST = 100

    def __init__(self, root):
        """Initialize the window, load data, and build the UI."""
        self.root = root
        self.root.title("CycleMate - Iteration Four")
        self.root.geometry("750x480")  # Fixed size for consistency

        self.current_user = None  # Stores which user is logged in

        load_accounts()  # Load all previously saved accounts

        # Build the user interface and update it for initial state
        self.build_ui()
        self.refresh_ui()

    # ==========================================
    # USER INTERFACE CREATION
    # ==========================================
    def build_ui(self):
        """Build all visible UI components and layout."""

        # ----- HEADER SECTION -----
        header = tk.Frame(self.root, bg="#e6f2ff", pady=8)
        header.pack(fill="x")

        # App Title
        tk.Label(
            header, text="♻ CycleMate",
            font=("Arial", 20, "bold"),
            bg="#e6f2ff", fg="#003366"
        ).pack(side="left", padx=12)

        # Subtitle
        tk.Label(
            header, text="Track, learn, and earn points for recycling",
            bg="#e6f2ff", fg="#003366"
        ).pack(side="left", padx=6)

        # ----- LOGIN / ACCOUNT SECTION -----
        account_frame = tk.Frame(self.root, pady=6)
        account_frame.pack(fill="x", padx=10)

        # Username input
        tk.Label(account_frame, text="Username:").grid(row=0, column=0, sticky="e")
        self.username_entry = tk.Entry(account_frame, width=15)
        self.username_entry.grid(row=0, column=1, padx=5)

        # Password input
        tk.Label(account_frame, text="Password:").grid(row=0, column=2, sticky="e")
        self.password_entry = tk.Entry(account_frame, show="*", width=15)
        self.password_entry.grid(row=0, column=3, padx=5)

        # Buttons for Login / Create / Logout
        tk.Button(account_frame, text="Login", bg="#d6eaf8", command=self.login).grid(row=0, column=4, padx=5)
        tk.Button(account_frame, text="Create Account", bg="#d6eaf8", command=self.create_account).grid(row=0, column=5, padx=5)
        tk.Button(account_frame, text="Logout", bg="#f5d6d6", command=self.logout).grid(row=0, column=6, padx=5)

        # Display status message (who is logged in)
        self.status_var = tk.StringVar(value="Not logged in")
        tk.Label(account_frame, textvariable=self.status_var, fg="#333").grid(row=0, column=7, padx=10)

        # Divider Line
        tk.Frame(self.root, height=2, bg="#cccccc").pack(fill="x", pady=6)

        # ----- RECYCLING SECTION -----
        middle = tk.Frame(self.root, padx=10, pady=6)
        middle.pack(fill="x")

        # Dropdown for selecting material
        tk.Label(middle, text="Select material:").grid(row=0, column=0, sticky="w")
        self.material_var = tk.StringVar(value=list(self.MATERIALS.keys())[0])
        tk.OptionMenu(middle, self.material_var, *self.MATERIALS.keys()).grid(row=1, column=0, sticky="w", pady=4)

        # Quantity entry
        tk.Label(middle, text="Quantity:").grid(row=0, column=1, sticky="w", padx=(12, 0))
        self.qty_entry = tk.Entry(middle, width=6)
        self.qty_entry.insert(0, "1")
        self.qty_entry.grid(row=1, column=1, sticky="w", padx=(12, 0))

        # Action buttons
        tk.Button(middle, text="Log Recycling", bg="#dff0d8", command=self.log_recycling).grid(row=1, column=2, padx=10)
        tk.Button(middle, text=f"Redeem {self.REDEEM_COST} pts", bg="#fff2cc", command=self.redeem_points).grid(row=1, column=3, padx=10)

        # ----- HISTORY AND STATISTICS -----
        bottom_frame = tk.Frame(self.root)
        bottom_frame.pack(fill="both", expand=True, padx=10, pady=6)

        # Left side: User’s recycling history
        left_panel = tk.Frame(bottom_frame)
        left_panel.pack(side="left", fill="both", expand=True)
        tk.Label(left_panel, text="History:", anchor="w").pack(anchor="w")
        self.history_list = tk.Listbox(left_panel, width=60, height=12, bg="#ffffff")
        self.history_list.pack(fill="both", expand=True)

        # Right side: Quick Stats section
        right_panel = tk.Frame(bottom_frame, bg="#f0f8ff", padx=10, pady=10)
        right_panel.pack(side="right", fill="y")
        tk.Label(right_panel, text="Quick Stats", bg="#f0f8ff", font=("Arial", 12, "bold")).pack()
        self.points_label = tk.Label(right_panel, text="Points: 0", bg="#f0f8ff", font=("Arial", 11))
        self.points_label.pack(pady=6)
        self.entries_label = tk.Label(right_panel, text="Entries: 0", bg="#f0f8ff")
        self.entries_label.pack(pady=4)

        # Bottom tip bar
        tk.Label(self.root, text="Tip: Use the dropdown to select materials.", bg="#eaeaea").pack(side="bottom", fill="x")

    # ==========================================
    # ACCOUNT MANAGEMENT
    # ==========================================
    def create_account(self):
        """Create a new user with a username and password."""
        u = self.username_entry.get().strip()
        p = self.password_entry.get().strip()
        if not u or not p:
            messagebox.showwarning("Create Account", "Please enter both a username and a password.")
            return
        if u in accounts:
            messagebox.showwarning("Create Account", "That username already exists.")
            return
        accounts[u] = {"password": p, "points": 0, "history": []}
        save_accounts()
        messagebox.showinfo("Create Account", f"Account '{u}' created successfully!")

    def login(self):
        """Verify credentials and log the user in."""
        u = self.username_entry.get().strip()
        p = self.password_entry.get().strip()
        if u in accounts and accounts[u]["password"] == p:
            self.current_user = u
            self.refresh_ui()
            messagebox.showinfo("Login", f"Welcome back, {u}!")
        else:
            messagebox.showerror("Login Failed", "Invalid username or password.")

    def logout(self):
        """Log the current user out and refresh UI."""
        if self.current_user:
            messagebox.showinfo("Logout", f"User '{self.current_user}' logged out.")
            self.current_user = None
            self.refresh_ui()

    # ==========================================
    # RECYCLING AND POINTS
    # ==========================================
    def log_recycling(self):
        """Record a recycling action and update history."""
        if not self.current_user:
            messagebox.showwarning("Not Logged In", "Please log in to record recycling.")
            return

        # Validate input
        try:
            qty = int(self.qty_entry.get())
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid Quantity", "Enter a positive number.")
            return

        # Get material and calculate earned points
        material = self.material_var.get()
        points_earned = self.MATERIALS[material] * qty

        # Update user's data
        add_points(self.current_user, points_earned)
        add_history_entry(self.current_user, material, qty, points_earned)

        # Update on-screen history
        self.history_list.insert(tk.END, f"{self.current_user}: {qty} x {material} (+{points_earned} pts)")
        self.refresh_ui()

    def redeem_points(self):
        """Redeem reward points if available."""
        if not self.current_user:
            messagebox.showwarning("Not Logged In", "Please log in to redeem rewards.")
            return
        if redeem_points(self.current_user, self.REDEEM_COST):
            messagebox.showinfo("Redeemed", f"You redeemed {self.REDEEM_COST} points for a reward!")
        else:
            messagebox.showinfo("Not Enough Points", f"You need {self.REDEEM_COST} points to redeem.")
        self.refresh_ui()

    # ==========================================
    # UI UPDATES
    # ==========================================
    def refresh_ui(self):
        """Update labels and information dynamically."""
        if not self.current_user:
            self.status_var.set("Not logged in")
            self.points_label.config(text="Points: 0")
            self.entries_label.config(text="Entries: 0")
            return

        u = self.current_user
        pts = accounts[u]["points"]
        entries = len(accounts[u]["history"])
        self.status_var.set(f"Logged in: {u}")
        self.points_label.config(text=f"Points: {pts}")
        self.entries_label.config(text=f"Entries: {entries}")


# ==========================================
# RUN THE APPLICATION
# ==========================================
if __name__ == "__main__":
    root = tk.Tk()
    app = CycleMateApp(root)
    root.mainloop()
