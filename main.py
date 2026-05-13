def penUp():
    turtle.pen(TurtlePenMode.UP)

def on_received_number(receivedNumber):
    music.play(music.string_playable("C D E F G A B C5 ", 120),
        music.PlaybackMode.UNTIL_DONE)
    radio.raise_event(EventBusSource.MICROBIT_ID_BUTTON_A,
        EventBusValue.MICROBIT_EVT_ANY)
    radio.set_transmit_serial_number(True)
    led.plot_bar_graph(0, 250, True)
radio.on_received_number(on_received_number)

def on_button_pressed_a():
    turtle.turn_left()
input.on_button_pressed(Button.A, on_button_pressed_a)

def on_button_pressed_ab():
    turtle.set_brightness(0)
input.on_button_pressed(Button.AB, on_button_pressed_ab)

def on_button_pressed_b():
    turtle.turn_right()
input.on_button_pressed(Button.B, on_button_pressed_b)

def on_gesture_shake():
    pass
input.on_gesture(Gesture.SHAKE, on_gesture_shake)

def penDown():
    turtle.pen(TurtlePenMode.DOWN)
    if input.sound_level() < 90:
        penUp()
        radio.send_number(90)
    else:
        penDown()
penDown()

def on_forever():
    pass
basic.forever(on_forever)
