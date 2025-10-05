import tkinter as tk
from tkinter import messagebox

# Reward system class
class RewardSystem:
    def __init__(self):
        self.points = 0

    def add_points(self, amount):
        self.points += amount

    def redeem_points(self, cost):
        if self.points >= cost:
            self.points -= cost
            return True
        return False

    def get_points(self):
        return self.points


# Core App
class CycleMateApp:
    MATERIALS = {
        "Plastic Bottle": 10,
        "Glass Bottle": 12,
        "Cardboard/Paper": 8,
        "Metal Can": 15
    }

    def __init__(self, root):
        self.root = root
        self.root.title("CycleMate - Iteration Two")
        self.reward_system = RewardSystem()
        self.setup_ui()

    def setup_ui(self):
        tk.Label(self.root, text="Welcome to CycleMate!", font=("Arial", 16, "bold")).pack(pady=10)

        # Dropdown for materials
        self.material_var = tk.StringVar(value="Plastic Bottle")
        tk.Label(self.root, text="Select Recycled Material:").pack()
        tk.OptionMenu(self.root, self.material_var, *self.MATERIALS.keys()).pack(pady=5)

        # Quantity entry
        self.qty_var = tk.StringVar(value="1")
        tk.Label(self.root, text="Enter Quantity:").pack()
        tk.Entry(self.root, textvariable=self.qty_var, width=10).pack(pady=5)

        # Buttons
        tk.Button(self.root, text="Recycle and Earn Points", command=self.recycle_material).pack(pady=5)
        tk.Button(self.root, text="Redeem Points", command=self.redeem_points).pack(pady=5)

        # Points display
        self.points_label = tk.Label(self.root, text="Total Points: 0", font=("Arial", 12))
        self.points_label.pack(pady=5)

        # History display
        tk.Label(self.root, text="Recycling History:").pack()
        self.history_box = tk.Listbox(self.root, width=50, height=8)
        self.history_box.pack(pady=5)

    def recycle_material(self):
        material = self.material_var.get()
        try:
            qty = int(self.qty_var.get())
            if qty <= 0:
                raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid Input", "Please enter a valid positive number for quantity.")
            return

        points_earned = self.MATERIALS[material] * qty
        self.reward_system.add_points(points_earned)
        self.points_label.config(text=f"Total Points: {self.reward_system.get_points()}")

        self.history_box.insert(tk.END, f"{qty} x {material} (+{points_earned} pts)")
        messagebox.showinfo("Success", f"Recycled {qty} {material}(s). Earned {points_earned} points!")

    def redeem_points(self):
        cost = 50
        if self.reward_system.redeem_points(cost):
            self.points_label.config(text=f"Total Points: {self.reward_system.get_points()}")
            messagebox.showinfo("Redeemed", f"You redeemed {cost} points for a reward!")
        else:
            messagebox.showwarning("Not Enough Points", f"You need {cost} points to redeem a reward.")


# Run App
if __name__ == "__main__":
    root = tk.Tk()
    app = CycleMateApp(root)
    root.mainloop()
