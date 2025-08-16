import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Cute Tic Tac Toe ✨")

        # 👇 This is the updated line
        self.bg_image = Image.open("background1.png")

        self.bg_photo = ImageTk.PhotoImage(self.bg_image.resize((400, 500)))

        self.canvas = tk.Canvas(root, width=400, height=500)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.current_player = "❌"
        self.symbols = {"❌": "⭕", "⭕": "❌"}

        self.buttons = []
        self.create_board()
        self.reset_button = tk.Button(root, text="💫 Play Again 💫", font=("Arial", 12, "bold"),
                                      bg="#FFB6C1", command=self.reset_game)
        self.reset_btn_window = self.canvas.create_window(150, 430, anchor="nw", window=self.reset_button)

    def create_board(self):
        for i in range(9):
            btn = tk.Button(self.root, text="", font=("Arial", 28), width=4, height=2,
                            bg="#FFF0F5", activebackground="#FFCCE5",
                            command=lambda i=i: self.on_click(i))
            x = 75 + (i % 3) * 80
            y = 100 + (i // 3) * 80
            self.canvas.create_window(x, y, window=btn)
            self.buttons.append(btn)

    def on_click(self, index):
        if self.buttons[index]["text"] == "":
            self.buttons[index]["text"] = self.current_player
            if self.check_winner(self.current_player):
                messagebox.showinfo("Game Over", f"🎉 Player {self.current_player} wins!")
                self.disable_buttons()
            elif self.check_draw():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.disable_buttons()
            else:
                self.current_player = self.symbols[self.current_player]

    def check_winner(self, player):
        win_combos = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]
        for combo in win_combos:
            if all(self.buttons[i]["text"] == player for i in combo):
                return True
        return False

    def check_draw(self):
        return all(btn["text"] != "" for btn in self.buttons)

    def disable_buttons(self):
        for btn in self.buttons:
            btn.config(state="disabled")

    def reset_game(self):
        for btn in self.buttons:
            btn.config(text="", state="normal")
        self.current_player = "❌"

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x500")
    app = TicTacToe(root)
    root.mainloop()

