# Importing the tkinter module for creating a simple GUI (Graphical User Interface)
# and messagebox for showing popup alerts and notifications
import tkinter as tk
from tkinter import messagebox


# ==============================
# CLASS: RewardSystem
# ==============================
# This class is responsible for handling the user's reward points.
# It keeps track of how many points the user has earned and allows points to be added.
class RewardSystem:
    def __init__(self):
        # Initialize the user's points to 0 when the app starts.
        self.points = 0

    def add_points(self, amount):
        # This method adds a specific number of points to the user's total.
        # For example, when a user recycles something, points are awarded.
        self.points += amount

    def get_points(self):
        # This method returns the current total number of points earned.
        return self.points


# ==============================
# CLASS: CycleMateApp
# ==============================
# This is the main application class that creates and manages the entire GUI.
# It allows users to input recyclable materials, earn points, and view a recycling guide.
class CycleMateApp:
    def __init__(self, root):
        # Initialize the main window (root) for the application.
        self.root = root
        # Set the window title (appears on the title bar).
        self.root.title("CycleMate - Iteration One")

        # Create an instance of RewardSystem to manage user points.
        self.reward_system = RewardSystem()

        # Call the function that builds the user interface.
        self.setup_ui()

    # ==============================
    # FUNCTION: setup_ui()
    # ==============================
    # This function defines the structure and layout of the user interface.
    def setup_ui(self):  
        # Create and display the app title label at the top.
        tk.Label(self.root, text="Welcome to CycleMate!", font=("Arial", 18, "bold")).pack(pady=10)

        # Create a variable to store user input (recycled material name).
        self.material_var = tk.StringVar()

        # Add a label above the input box to prompt the user.
        tk.Label(self.root, text="Enter Recycled Material:").pack()

        # Add an entry box (text field) where the user can type what material they recycled.
        tk.Entry(self.root, textvariable=self.material_var, width=30).pack(pady=5)

        # Create a button that the user clicks to submit the material.
        # When clicked, it calls the recycle_material() function.
        tk.Button(self.root, text="Recycle and Earn Points", command=self.recycle_material).pack(pady=10)

        # Display a label showing the user’s total points.
        # Initially, it shows 0 points since the user hasn’t recycled anything yet.
        self.points_label = tk.Label(self.root, text="Total Points: 0", font=("Arial", 14))
        self.points_label.pack(pady=5)

        # Create a "Help" button that opens a guide on recyclable materials.
        tk.Button(self.root, text="What Can I Recycle?", command=self.show_guide).pack(pady=10)


    # ==============================
    # FUNCTION: recycle_material()
    # ==============================
    # This function is triggered when the user clicks "Recycle and Earn Points".
    # It checks if the input box has a valid material name and adds points accordingly.
    def recycle_material(self):
        # Get the user’s input, remove extra spaces, and convert it to lowercase.
        material = self.material_var.get().strip().lower()

        # Check if the user entered a material (not left blank).
        if material:
            # Add 10 points to the user’s score for each recycled item.
            # (Fixed points for simplicity in this iteration.)
            self.reward_system.add_points(10)

            # Clear the input box for the next entry.
            self.material_var.set("")

            # Update the label showing the total points.
            self.points_label.config(text=f"Total Points: {self.reward_system.get_points()}")

            # Show a success message popup to the user.
            messagebox.showinfo("Success", "Thanks for recycling! You earned 10 points.")
        else:
            # If the user didn’t enter anything, show a warning message.
            messagebox.showwarning("Input Error", "Please enter a material.")


    # ==============================
    # FUNCTION: show_guide()
    # ==============================
    # This function opens a popup guide showing what materials are recyclable.
    def show_guide(self):
        # The guide is stored as a string that lists recyclable items.
        guide = (
            "Recyclable Materials:\n"
            "- Paper, Cardboard\n"
            "- Plastic Bottles\n"
            "- Glass Jars and Bottles\n"
            "- Metal Cans\n\n"
            "Avoid recycling contaminated or greasy items!"
        )

        # Display the guide in an information popup.
        messagebox.showinfo("Recycling Guide", guide)


# ==============================
# PROGRAM ENTRY POINT
# ==============================
# This section runs the app when the Python file is executed directly.
if __name__ == "__main__":
    # Create the main window object.
    root = tk.Tk()

    # Pass the window object to the CycleMateApp class to initialize the app.
    app = CycleMateApp(root)

    # Start the Tkinter main event loop.
    # This keeps the window open and responsive to user actions.
    root.mainloop()
