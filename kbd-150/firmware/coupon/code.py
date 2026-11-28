import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation

keyboard = KMKKeyboard()

# 3 columns on GP0-GP2, 3 rows on GP29-GP27 (same pins the full board will use)
keyboard.col_pins = (board.GP0, board.GP1, board.GP2)
keyboard.row_pins = (board.GP29, board.GP28, board.GP27)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

keyboard.keymap = [[
    KC.A, KC.B, KC.C,
    KC.D, KC.E, KC.F,
    KC.G, KC.H, KC.I,
]]

if __name__ == '__main__':
    keyboard.go()
