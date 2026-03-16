from tkinter import DISABLED, Tk, Button

board = [ [ None for _ in range(3) ] for _ in range(3) ]
current_player = "X"
buttons = []


def check_winner():
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != None: # row
            return [ i*3, 1 + i*3, 2 + i*3 ]
        if board[0][i] == board[1][i] == board[2][i] != None: # column
            return [ i, i + 3, i + 6 ]
    if board[0][0] == board[1][1] == board[2][2] != None: # diagonal
        return [0, 4, 8]
    if board[0][2] == board[1][1] == board[2][0] != None: # diagonal
        return [2, 4, 6]
    return None


def button_callback(button_index):
    global current_player
    row, column = divmod(button_index, 3)
    
    # assign player
    board[row][column] = current_player
    buttons[button_index]['text'] = current_player
    buttons[button_index].config(state=DISABLED)
    
    # check if win
    win_line = check_winner()
    if win_line != None:
        for btn in buttons:
            btn.config(state=DISABLED)
        for btn in win_line:
            buttons[btn]['bg'] = "darkgreen"

    # check draw
    is_full_board = all(cell != None for row in board for cell in row)
    if is_full_board:
        for button in buttons:
            button['bg'] = 'yellow'
    
    # swap player
    current_player = "O" if current_player == "X" else "X"


def create_button(button_index):
    return Button(
            root,
            text=str(""),
            command=lambda: button_callback(button_index),
            width=int(500/3),
            height=int(500/3),
            font=("Calibri", 40, "bold")
            )


# create window
root = Tk()
root.title("Naughts and Crosses")
root.geometry("500x500")
#create grid
for i in range(3):
    root.columnconfigure(i, weight=1)
    root.rowconfigure(i, weight=1)
# create buttons
for index in range(9):
    btn = create_button(index)
    btn.grid(row=(index) // 3, column=(index) % 3)
    buttons.append(btn)

root.mainloop()
