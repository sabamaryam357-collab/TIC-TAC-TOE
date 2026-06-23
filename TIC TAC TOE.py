import tkinter as tk
from tkinter import messagebox
import random


class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.geometry("500x650")
        self.root.configure(bg="#2c3e50")

        self.current_player = "X"
        self.board = [""] * 9

        self.x_wins = 0
        self.o_wins = 0

        # MODE (PVP or AI)
        self.mode = "PVP"

        # TITLE
        self.title = tk.Label(
            root,
            text="TIC TAC TOE",
            font=("Arial", 24, "bold"),
            bg="#2c3e50",
            fg="#f1c40f"
        )
        self.title.pack(pady=8)

        # SCORE
        self.score = tk.Label(
            root,
            text="X: 0   |   O: 0",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="#1abc9c"
        )
        self.score.pack()

        # STATUS
        self.status = tk.Label(
            root,
            text="Player X Turn",
            font=("Arial", 14, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        self.status.pack(pady=5)

        # MODE BUTTONS
        self.mode_frame = tk.Frame(root, bg="#2c3e50")
        self.mode_frame.pack(pady=5)

        tk.Button(
            self.mode_frame,
            text="Player vs Player",
            bg="#3498db",
            fg="white",
            command=self.set_pvp
        ).grid(row=0, column=0, padx=5)

        tk.Button(
            self.mode_frame,
            text="Player vs AI",
            bg="#e67e22",
            fg="white",
            command=self.set_ai
        ).grid(row=0, column=1, padx=5)

        # BOARD
        self.frame = tk.Frame(root, bg="#2c3e50")
        self.frame.pack(pady=10)

        self.buttons = []

        box_color = "#2980b9"

        for r in range(3):
            for c in range(3):
                btn = tk.Button(
                    self.frame,
                    text="",
                    font=("Arial", 28, "bold"),
                    width=4,
                    height=2,
                    bg=box_color,
                    fg="white",
                    activebackground="#1f618d",
                    command=lambda r=r, c=c: self.move(r, c)
                )
                btn.grid(row=r, column=c, padx=5, pady=5)
                self.buttons.append(btn)

        # BUTTONS
        self.btn_frame = tk.Frame(root, bg="#2c3e50")
        self.btn_frame.pack(pady=10)

        tk.Button(
            self.btn_frame,
            text="New Game",
            bg="#27ae60",
            fg="white",
            command=self.new_game
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            self.btn_frame,
            text="Reset",
            bg="#e74c3c",
            fg="white",
            command=self.reset
        ).grid(row=0, column=1, padx=10)

    # ---------------- MODE ----------------
    def set_pvp(self):
        self.mode = "PVP"
        self.reset()

    def set_ai(self):
        self.mode = "AI"
        self.reset()

    # ---------------- MOVE ----------------
    def move(self, r, c):
        i = r * 3 + c

        if self.board[i] == "":
            self.board[i] = self.current_player

            color = "#f1c40f" if self.current_player == "X" else "#e67e22"

            self.buttons[i].config(text=self.current_player, fg=color)

            if self.check_win():
                if self.current_player == "X":
                    self.x_wins += 1
                else:
                    self.o_wins += 1

                self.update_score()

                messagebox.showinfo("Game Over", f"{self.current_player} Wins!")
                self.disable()
                return

            if "" not in self.board:
                messagebox.showinfo("Game Over", "Draw!")
                return

            self.current_player = "O" if self.current_player == "X" else "X"
            self.status.config(text=f"Player {self.current_player} Turn")

            # AI TURN
            if self.mode == "AI" and self.current_player == "O":
                self.root.after(400, self.ai_move)

    # ---------------- AI ----------------
    def ai_move(self):

        # 1. WIN IF POSSIBLE
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "O"
                if self.check_win():
                    self.buttons[i].config(text="O", fg="#e67e22")
                    self.o_wins += 1
                    self.update_score()
                    messagebox.showinfo("Game Over", "AI Wins!")
                    self.disable()
                    return
                self.board[i] = ""

        # 2. BLOCK PLAYER
        for i in range(9):
            if self.board[i] == "":
                self.board[i] = "X"
                if self.check_win():
                    self.board[i] = "O"
                    self.buttons[i].config(text="O", fg="#e67e22")
                    self.board[i] = "O"
                    self.current_player = "X"
                    self.status.config(text="Player X Turn")
                    return
                self.board[i] = ""

        # 3. RANDOM MOVE
        empty = [i for i in range(9) if self.board[i] == ""]
        if not empty:
            return

        move = random.choice(empty)

        self.board[move] = "O"
        self.buttons[move].config(text="O", fg="#e67e22")

        if self.check_win():
            self.o_wins += 1
            self.update_score()
            messagebox.showinfo("Game Over", "AI Wins!")
            self.disable()
            return

        if "" not in self.board:
            messagebox.showinfo("Game Over", "Draw!")
            return

        self.current_player = "X"
        self.status.config(text="Player X Turn")

    # ---------------- WIN CHECK ----------------
    def check_win(self):
        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]

        for a, b, c in wins:
            if self.board[a] == self.board[b] == self.board[c] != "":
                self.buttons[a].config(bg="#2ecc71")
                self.buttons[b].config(bg="#2ecc71")
                self.buttons[c].config(bg="#2ecc71")
                return True

        return False

    # ---------------- SCORE ----------------
    def update_score(self):
        self.score.config(text=f"X: {self.x_wins}   |   O: {self.o_wins}")

    # ---------------- RESET ----------------
    def reset(self):
        self.current_player = "X"
        self.board = [""] * 9

        for b in self.buttons:
            b.config(text="", bg="#2980b9", state=tk.NORMAL)

        self.status.config(text="Player X Turn")

    # ---------------- NEW GAME ----------------
    def new_game(self):
        self.x_wins = 0
        self.o_wins = 0
        self.update_score()
        self.reset()

    # ---------------- DISABLE ----------------
    def disable(self):
        for b in self.buttons:
            b.config(state=tk.DISABLED)


root = tk.Tk()
game = TicTacToe(root)
root.mainloop()