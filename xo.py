import tkinter as tk
from tkinter import messagebox

# إعداد الواجهة
window = tk.Tk()
window.title("لعبة XO")
window.geometry("300x350")

current_player = "X"
buttons = [[None for _ in range(3)] for _ in range(3)]

def check_winner():
    for i in range(3):
        # تحقق من الصفوف والأعمدة
        if buttons[i][0]['text'] == buttons[i][1]['text'] == buttons[i][2]['text'] != "":
            return True
        if buttons[0][i]['text'] == buttons[1][i]['text'] == buttons[2][i]['text'] != "":
            return True

    # تحقق من القطرين
    if buttons[0][0]['text'] == buttons[1][1]['text'] == buttons[2][2]['text'] != "":
        return True
    if buttons[0][2]['text'] == buttons[1][1]['text'] == buttons[2][0]['text'] != "":
        return True

    return False

def is_draw():
    for row in buttons:
        for btn in row:
            if btn['text'] == "":
                return False
    return True

def on_click(i, j):
    global current_player

    if buttons[i][j]['text'] == "":
        buttons[i][j]['text'] = current_player
        if check_winner():
            messagebox.showinfo("انتهت اللعبة", f"اللاعب {current_player} فاز!")
            reset_game()
        elif is_draw():
            messagebox.showinfo("تعادل", "المباراة انتهت بالتعادل!")
            reset_game()
        else:
            current_player = "O" if current_player == "X" else "X"

def reset_game():
    global current_player
    current_player = "X"
    for row in buttons:
        for btn in row:
            btn['text'] = ""

# واجهة اللعبة
frame = tk.Frame(window)
frame.pack()

for i in range(3):
    for j in range(3):
        btn = tk.Button(frame, text="", font=('Arial', 20), width=5, height=2,
                        command=lambda i=i, j=j: on_click(i, j))
        btn.grid(row=i, column=j)
        buttons[i][j] = btn

# زر إعادة التشغيل
reset_button = tk.Button(window, text="إعادة تشغيل", font=('Arial', 12), command=reset_game)
reset_button.pack(pady=10)

window.mainloop()
