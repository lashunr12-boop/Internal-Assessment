# Importing tkinter for creating GUI applications
# and messagebox for displaying pop-up messages and notifications.
import tkinter as tk
from tkinter import messagebox


# ====================================
# CLASS: RewardSystem
# ====================================
# The RewardSystem class is responsible for managing all user points.
# It now includes an additional function for redeeming points,
# which makes it more interactive and rewarding for users.
class RewardSystem:
    def __init__(self):
        # Initialize total user points to 0 at the start of the app.
        self.points = 0

    # Function to add a given number of points to the total.
    def add_points(self, amount):
        self.points += amount

    # Function to redeem points when the user wants to claim a reward.
    # It checks if the user has enough points before subtracting them.
    def redeem_points(self, cost):
        if self.points >= cost:  # Only allow redemption if enough points are available.
            self.points -= cost
            return True  # Return True if redemption was successful.
        return False  # Otherwise, return False (not enough points).

    # Function to retrieve the total current points.
    def get_points(self):
        return self.points


# ====================================
# CLASS: CycleMateApp
# ====================================
# This class controls the main graphical user interface of the application.
# It builds the layout, manages user input, and interacts with the RewardSystem.
class CycleMateApp:
    # A dictionary that stores recyclable materials as keys
    # and their respective point values as values.
    MATERIALS = {
        "Plastic Bottle": 10,
        "Glass Bottle": 12,
        "Cardboard/Paper": 8,
        "Metal Can": 15
    }

    def __init__(self, root):
        # Initialize the main application window.
        self.root = root
        self.root.title("CycleMate - Iteration Two")

        # Create an instance of the RewardSystem class.
        self.reward_system = RewardSystem()

        # Call the method to design the user interface.
        self.setup_ui()

    # ====================================
    # FUNCTION: setup_ui()
    # ====================================
    # This function creates all the widgets (labels, buttons, input boxes, etc.)
    # and arranges them on the main window.
    def setup_ui(self):
        # Title Label
        tk.Label(self.root, text="Welcome to CycleMate!", font=("Arial", 16, "bold")).pack(pady=10)

        # Dropdown Menu for selecting the recyclable material.
        # The dropdown options come from the MATERIALS dictionary.
        self.material_var = tk.StringVar(value="Plastic Bottle")
        tk.Label(self.root, text="Select Recycled Material:").pack()
        tk.OptionMenu(self.root, self.material_var, *self.MATERIALS.keys()).pack(pady=5)

        # Entry box for users to input the quantity of materials recycled.
        self.qty_var = tk.StringVar(value="1")
        tk.Label(self.root, text="Enter Quantity:").pack()
        tk.Entry(self.root, textvariable=self.qty_var, width=10).pack(pady=5)

        # Buttons for main actions.
        # "Recycle and Earn Points" triggers recycle_material()
        # "Redeem Points" triggers redeem_points()
        tk.Button(self.root, text="Recycle and Earn Points", command=self.recycle_material).pack(pady=5)
        tk.Button(self.root, text="Redeem Points", command=self.redeem_points).pack(pady=5)

        # Display current total points.
        self.points_label = tk.Label(self.root, text="Total Points: 0", font=("Arial", 12))
        self.points_label.pack(pady=5)

        # Add a section to display recycling history (using a Listbox).
        tk.Label(self.root, text="Recycling History:").pack()
        self.history_box = tk.Listbox(self.root, width=50, height=8)
        self.history_box.pack(pady=5)

    # ====================================
    # FUNCTION: recycle_material()
    # ====================================
    # This method is triggered when a user clicks "Recycle and Earn Points".
    # It calculates points based on the material type and quantity recycled.
    def recycle_material(self):
        material = self.material_var.get()  # Get selected material from dropdown.

        try:
            # Convert user-entered quantity to an integer.
            qty = int(self.qty_var.get())
            # Ensure the quantity is positive (no zero or negative numbers allowed).
            if qty <= 0:
                raise ValueError
        except ValueError:
            # If the quantity input is invalid, show an error message.
            messagebox.showwarning("Invalid Input", "Please enter a valid positive number for quantity.")
            return  # Stop execution here if invalid.

        # Calculate total points earned = material’s point value * quantity.
        points_earned = self.MATERIALS[material] * qty

        # Add those points to the user’s total.
        self.reward_system.add_points(points_earned)

        # Update the points display label.
        self.points_label.config(text=f"Total Points: {self.reward_system.get_points()}")

        # Add the action to the recycling history listbox.
        self.history_box.insert(tk.END, f"{qty} x {material} (+{points_earned} pts)")

        # Show confirmation message.
        messagebox.showinfo("Success", f"Recycled {qty} {material}(s). Earned {points_earned} points!")

    # ====================================
    # FUNCTION: redeem_points()
    # ====================================
    # This method allows users to redeem points for rewards.
    # A fixed cost (50 points) is used in this version for simplicity.
    def redeem_points(self):
        cost = 50  # Fixed number of points needed to redeem a reward.

        # Check if the user has enough points to redeem.
        if self.reward_system.redeem_points(cost):
            # If yes, update total points display and show success message.
            self.points_label.config(text=f"Total Points: {self.reward_system.get_points()}")
            messagebox.showinfo("Redeemed", f"You redeemed {cost} points for a reward!")
        else:
            # If not enough points, show a warning message.
            messagebox.showwarning("Not Enough Points", f"You need {cost} points to redeem a reward.")


# ====================================
# PROGRAM ENTRY POINT
# ====================================
# This ensures that the app runs only when executed directly (not imported as a module).
if __name__ == "__main__":
    root = tk.Tk()               # Create the main window.
    app = CycleMateApp(root)     # Initialize the app with the window.
    root.mainloop()              # Start the event loop (keeps the window open).
