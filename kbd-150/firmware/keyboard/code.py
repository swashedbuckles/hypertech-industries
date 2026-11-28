import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation
from kmk.modules.layers import Layers

keyboard = KMKKeyboard()
keyboard.modules.append(Layers())

# 12 columns on GP0-GP11, 5 rows on GP29, GP28, GP27, GP26, GP15
keyboard.col_pins = (
    board.GP0, board.GP1, board.GP2, board.GP3, board.GP4, board.GP5,
    board.GP6, board.GP7, board.GP8, board.GP9, board.GP10, board.GP11,
)
keyboard.row_pins = (board.GP29, board.GP28, board.GP27, board.GP26, board.GP15)
keyboard.diode_orientation = DiodeOrientation.COL2ROW

FN = KC.MO(1)
_ = KC.TRNS

keyboard.keymap = [
    [  # layer 0: typing
        KC.GRV,  KC.N1, KC.N2, KC.N3, KC.N4, KC.N5, KC.N6, KC.N7, KC.N8, KC.N9, KC.N0,   KC.BSPC,
        KC.TAB,  KC.Q,  KC.W,  KC.E,  KC.R,  KC.T,  KC.Y,  KC.U,  KC.I,  KC.O,  KC.P,    KC.BSLS,
        KC.ESC,  KC.A,  KC.S,  KC.D,  KC.F,  KC.G,  KC.H,  KC.J,  KC.K,  KC.L,  KC.SCLN, KC.QUOT,
        KC.LSFT, KC.Z,  KC.X,  KC.C,  KC.V,  KC.B,  KC.N,  KC.M,  KC.COMM, KC.DOT, KC.SLSH, KC.ENT,
        KC.LCTL, KC.LGUI, KC.LALT, FN, KC.SPC, KC.SPC, KC.SPC, KC.SPC, KC.LEFT, KC.DOWN, KC.UP, KC.RGHT,
    ],
    [  # layer 1: hold FN for F-keys
        KC.F1, KC.F2, KC.F3, KC.F4, KC.F5, KC.F6, KC.F7, KC.F8, KC.F9, KC.F10, KC.F11, KC.F12,
        _, _, _, _, _, _, _, _, _, _, _, _,
        _, _, _, _, _, _, _, _, _, _, _, _,
        _, _, _, _, _, _, _, _, _, _, _, _,
        _, _, _, _, _, _, _, _, _, _, _, _,
    ],
]

if __name__ == '__main__':
    keyboard.go()
