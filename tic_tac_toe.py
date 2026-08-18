import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Game settings
# -----------------------------
BG_COLOR = "#0f172a"
CARD_COLOR = "#1e293b"
X_COLOR = "#38bdf8"
O_COLOR = "#f472b6"
TEXT_COLOR = "#f8fafc"
BUTTON_COLOR = "#334155"
HOVER_COLOR = "#475569"
WIN_COLOR = "#22c55e"

board = [""] * 9
current_player = "X"
game_over = False
x_score = 0
o_score = 0

# -----------------------------
# Create window
# -----------------------------
root = tk.Tk()
root.title("Tic-Tac-Toe")
root.geometry("500x650")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

# -----------------------------
# Title
# -----------------------------
title = tk.Label(
    root,
    text="TIC • TAC • TOE",
    font=("Arial", 28, "bold"),
    bg=BG_COLOR,
    fg=TEXT_COLOR
)
title.pack(pady=(25, 5))

subtitle = tk.Label(
    root,
    text="Classic game • Modern style",
    font=("Arial", 11),
    bg=BG_COLOR,
    fg="#94a3b8"
)
subtitle.pack()

# -----------------------------
# Score board
# -----------------------------
score_frame = tk.Frame(root, bg=CARD_COLOR)
score_frame.pack(pady=20, padx=30, fill="x")

x_label = tk.Label(
    score_frame,
    text="PLAYER X\n0",
    font=("Arial", 18, "bold"),
    bg=CARD_COLOR,
    fg=X_COLOR,
    width=10,
    pady=12
)
x_label.pack(side="left", expand=True)

o_label = tk.Label(
    score_frame,
    text="PLAYER O\n0",
    font=("Arial", 18, "bold"),
    bg=CARD_COLOR,
    fg=O_COLOR,
    width=10,
    pady=12
)
o_label.pack(side="right", expand=True)

# -----------------------------
# Turn indicator
# -----------------------------
turn_label = tk.Label(
    root,
    text="Player X's Turn",
    font=("Arial", 15, "bold"),
    bg=BG_COLOR,
    fg=X_COLOR
)
turn_label.pack(pady=5)

# -----------------------------
# Game board
# -----------------------------
board_frame = tk.Frame(root, bg=BG_COLOR)
board_frame.pack(pady=15)

buttons = []

def button_hover(event):
    if event.widget["text"] == "":
        event.widget.config(bg=HOVER_COLOR)

def button_leave(event):
    if event.widget["text"] == "":
        event.widget.config(bg=BUTTON_COLOR)

for i in range(9):
    button = tk.Button(
        board_frame,
        text="",
        font=("Arial", 35, "bold"),
        width=4,
        height=1,
        bg=BUTTON_COLOR,
        fg=TEXT_COLOR,
        activebackground=HOVER_COLOR,
        activeforeground=TEXT_COLOR,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=lambda i=i: make_move(i)
    )

    row = i // 3
    col = i % 3

    button.grid(
        row=row,
        column=col,
        padx=5,
        pady=5
    )

    button.bind("<Enter>", button_hover)
    button.bind("<Leave>", button_leave)

    buttons.append(button)

# -----------------------------
# Winning combinations
# -----------------------------
winning_combinations = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6)
]

# -----------------------------
# Make a move
# -----------------------------
def make_move(index):
    global current_player, game_over

    if board[index] != "" or game_over:
        return

    board[index] = current_player

    buttons[index].config(
        text=current_player,
        fg=X_COLOR if current_player == "X" else O_COLOR
    )

    winner = check_winner()

    if winner:
        game_over = True
        highlight_winner(winner)
        update_score()

        winner_name = f"Player {current_player}"

        turn_label.config(
            text=f"{winner_name} Wins! 🎉",
            fg=WIN_COLOR
        )

        root.after(
            500,
            lambda: messagebox.showinfo(
                "Game Over",
                f"{winner_name} wins!"
            )
        )

        return

    if "" not in board:
        game_over = True

        turn_label.config(
            text="It's a Draw! 🤝",
            fg="#facc15"
        )

        root.after(
            500,
            lambda: messagebox.showinfo(
                "Game Over",
                "It's a draw!"
            )
        )

        return

    # Switch player
    current_player = "O" if current_player == "X" else "X"

    turn_label.config(
        text=f"Player {current_player}'s Turn",
        fg=X_COLOR if current_player == "X" else O_COLOR
    )

# -----------------------------
# Check winner
# -----------------------------
def check_winner():
    for combo in winning_combinations:
        a, b, c = combo

        if (
            board[a] != ""
            and board[a] == board[b]
            and board[a] == board[c]
        ):
            return combo

    return None

# -----------------------------
# Highlight winning cells
# -----------------------------
def highlight_winner(combo):
    for index in combo:
        buttons[index].config(
            bg=WIN_COLOR,
            fg="#ffffff"
        )

# -----------------------------
# Update score
# -----------------------------
def update_score():
    global x_score, o_score

    if current_player == "X":
        x_score += 1
    else:
        o_score += 1

    x_label.config(
        text=f"PLAYER X\n{x_score}"
    )

    o_label.config(
        text=f"PLAYER O\n{o_score}"
    )

# -----------------------------
# Reset game
# -----------------------------
def reset_game():
    global board, current_player, game_over

    board = [""] * 9
    current_player = "X"
    game_over = False

    for button in buttons:
        button.config(
            text="",
            bg=BUTTON_COLOR,
            fg=TEXT_COLOR
        )

    turn_label.config(
        text="Player X's Turn",
        fg=X_COLOR
    )

# -----------------------------
# Reset everything
# -----------------------------
def reset_all():
    global x_score, o_score

    x_score = 0
    o_score = 0

    x_label.config(text="PLAYER X\n0")
    o_label.config(text="PLAYER O\n0")

    reset_game()

# -----------------------------
# Control buttons
# -----------------------------
control_frame = tk.Frame(root, bg=BG_COLOR)
control_frame.pack(pady=20)

restart_button = tk.Button(
    control_frame,
    text="↻  New Game",
    font=("Arial", 13, "bold"),
    bg=X_COLOR,
    fg="#0f172a",
    activebackground="#7dd3fc",
    relief="flat",
    bd=0,
    padx=25,
    pady=10,
    cursor="hand2",
    command=reset_game
)
restart_button.pack(side="left", padx=8)

reset_button = tk.Button(
    control_frame,
    text="Reset Score",
    font=("Arial", 13, "bold"),
    bg=BUTTON_COLOR,
    fg=TEXT_COLOR,
    activebackground=HOVER_COLOR,
    relief="flat",
    bd=0,
    padx=25,
    pady=10,
    cursor="hand2",
    command=reset_all
)
reset_button.pack(side="left", padx=8)

# -----------------------------
# Footer
# -----------------------------
footer = tk.Label(
    root,
    text="First to get 3 in a row wins!",
    font=("Arial", 10),
    bg=BG_COLOR,
    fg="#64748b"
)
footer.pack(pady=5)

# Start game
root.mainloop()
