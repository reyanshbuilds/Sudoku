from tkinter import *
import random

root = Tk()
root.geometry("900x1100")
canvas = Canvas(root, width=900, height=1100)
canvas.pack()


class Setup:
    def __init__(self, canvas, play, mode=9):
        self.canvas = canvas
        self.play = play
        self.set_mode(mode)

    def set_mode(self, mode):
        # Clear old buttons
        if hasattr(self, "game_btns"):
            for btn in self.game_btns:
                btn.destroy()

        self.game_btns = []
        self.solution_list = []

        # Mode determines box size and grid size
        if mode == 4:      # 2x2 boxes → 4x4 Sudoku
            self.box = 2
            self.size = 4
        elif mode == 9:    # 3x3 boxes → 9x9 Sudoku
            self.box = 3
            self.size = 9
        elif mode == 16:   # 4x4 boxes → 16x16 Sudoku
            self.box = 4
            self.size = 16

        self.cells_removed = self.size * self.size // 2
        self.cell = 700 / self.size

        # Build grid
        y_pos = 250
        for i in range(self.size):
            x_pos = 100
            for j in range(self.size):

                value = (i * self.box + i // self.box + j) % self.size + 1

                btn = Button(root,
                             text=value,
                             font=("Helvetica", int(700/self.size/2)),
                             command=lambda idx=len(self.game_btns): self.play.game(idx))

                self.game_btns.append(btn)
                self.solution_list.append(value)

                self.canvas.create_window(
                    x_pos + self.cell/2,
                    y_pos + self.cell/2,
                    window=btn,
                    width=self.cell,
                    height=self.cell
                )

                x_pos += self.cell
            y_pos += self.cell

    def shuffle(self):
        digits = list(range(1, self.size + 1))
        random.shuffle(digits)
        digits_map = {i+1: digits[i] for i in range(self.size)}

        for btn in self.game_btns:
            old = int(btn.cget("text"))
            new = digits_map[old]
            btn.config(text=new)

        self.solution_list = [digits_map[val] for val in self.solution_list]

    def remove(self):
        for btn in self.game_btns:
            btn.config(state=NORMAL)

        positions = random.sample(range(self.size * self.size), self.cells_removed)

        for i in range(self.size * self.size):
            if i in positions:
                self.game_btns[i].config(text='', state=NORMAL)
            else:
                self.game_btns[i].config(state=DISABLED)


class Play:
    def __init__(self, canvas, setup):
        self.canvas = canvas
        self.setup = setup

        # Draggable mode selector
        self.mode_slider = Scale(root, from_=0, to=2, orient=HORIZONTAL,
                                 length=600, command=self.change_mode)
        self.canvas.create_window(450, 60, window=self.mode_slider)

        self.mode_text = canvas.create_text(450, 130,
                                            text="3×3 Square (Default)",
                                            font=("Helvetica", 22),
                                            fill="black")

        self.display_text = canvas.create_text(450, 180,
                                               text='Keep Solving',
                                               font=("Helvetica", 26),
                                               fill='blue')

        self.submit_btn = Button(root, text='Submit', command=self.check, font=("Helvetica", 12))
        self.canvas.create_window(450, 1000, window=self.submit_btn,
                          width=150, height=50)

        self.solve_btn = Button(root, text='Auto Solve', command=self.auto_solve, font=("Helvetica", 12))
        self.canvas.create_window(700, 1000, window=self.solve_btn,
                          width=150, height=50)

        self.reset_btn = Button(root, text='Reset', command=self.reset, font=("Helvetica", 12))
        self.canvas.create_window(200, 1000, window=self.reset_btn,
                          width=150, height=50)

        self.update_options()

    def update_options(self):
        self.options = [str(i) for i in range(1, self.setup.size + 1)] + ['']

    def change_mode(self, value):
        value = int(value)

        if value == 0:
            mode = 4
            self.canvas.itemconfig(self.mode_text, text="2×2 Square (4×4 Sudoku)")
        elif value == 1:
            mode = 9
            self.canvas.itemconfig(self.mode_text, text="3×3 Square (9×9 Sudoku)")
        else:
            mode = 16
            self.canvas.itemconfig(self.mode_text, text="4×4 Square (16×16 Sudoku)")

        self.setup.set_mode(mode)
        self.update_options()
        self.setup.shuffle()
        self.setup.remove()
        self.canvas.itemconfig(self.display_text, text='Keep Solving', fill='blue')

    def auto_solve(self):
        for i in range(self.setup.size * self.setup.size):
            correct = str(self.setup.solution_list[i])
            self.setup.game_btns[i].config(text=correct, state=NORMAL)

        self.canvas.itemconfig(self.display_text, text='Solution Filled', fill='purple')

    def check(self):
        errors = []

        for i in range(self.setup.size * self.setup.size):
            user_value = str(self.setup.game_btns[i].cget("text"))
            solution_value = str(self.setup.solution_list[i])

            if user_value != solution_value:
                errors.append(i)

        if not errors:
            self.canvas.itemconfig(self.display_text, text='You Solved It!', fill='light green')
        else:
            self.canvas.itemconfig(self.display_text, text='Try Again', fill='red')

    def game(self, index):
        btn = self.setup.game_btns[index]

        if btn.cget("state") == DISABLED:
            return

        current = btn.cget("text")
        if current not in self.options:
            current = ''

        i = self.options.index(current)
        next_i = (i + 1) % len(self.options)

        btn.config(text=self.options[next_i])

    def reset(self):
        self.canvas.itemconfig(self.display_text, text='Keep Solving', fill='blue')
        self.setup.set_mode(self.setup.size)
        self.update_options()
        self.setup.shuffle()
        self.setup.remove()


s = Setup(canvas, None)
p = Play(canvas, s)
s.play = p

s.shuffle()
s.remove()

root.mainloop()
