import tkinter as tk
from tkinter import messagebox

class RewardSystem:
    def __init__(self):
        self.points = 0

    def add_points(self, amount):
        self.points += amount

    def get_points(self):
        return self.points

# Core Application (Cycle mate)
class CycleMateApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CycleMate - Iteration One")
        self.reward_system = RewardSystem()
        self.setup_ui()

    def setup_ui(self):  
        # Title
        tk.Label(self.root, text="Welcome to CycleMate!", font=("Arial", 18, "bold")).pack(pady=10)

        # Recycling Material Input
        self.material_var = tk.StringVar()
        tk.Label(self.root, text="Enter Recycled Material:").pack()
        tk.Entry(self.root, textvariable=self.material_var, width=30).pack(pady=5)

        # Submit Button
        tk.Button(self.root, text="Recycle and Earn Points", command=self.recycle_material).pack(pady=10)

        # Points Display
        self.points_label = tk.Label(self.root, text="Total Points: 0", font=("Arial", 14))
        self.points_label.pack(pady=5)

        # Help Button
        tk.Button(self.root, text="What Can I Recycle?", command=self.show_guide).pack(pady=10)

    def recycle_material(self):
        material = self.material_var.get().strip().lower()
        if material:
            self.reward_system.add_points(10)  # fixed points for simplicity
            self.material_var.set("")
            self.points_label.config(text=f"Total Points: {self.reward_system.get_points()}")
            messagebox.showinfo("Success", "Thanks for recycling! You earned 10 points.")
        else:
            messagebox.showwarning("Input Error", "Please enter a material.")

    def show_guide(self):
        guide = (
            "Recyclable Materials:\n"
            "- Paper, Cardboard\n"
            "- Plastic Bottles\n"
            "- Glass Jars and Bottles\n"
            "- Metal Cans\n\n"
            "Avoid recycling contaminated or greasy items!"
        )
        messagebox.showinfo("Recycling Guide", guide)

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = CycleMateApp(root)
    root.mainloop()
