function penUp() {
    turtle.pen(TurtlePenMode.Up)
}

radio.onReceivedNumber(function on_received_number(receivedNumber: number) {
    music.play(music.stringPlayable("C D E F G A B C5 ", 120), music.PlaybackMode.UntilDone)
    radio.raiseEvent(EventBusSource.MICROBIT_ID_BUTTON_A, EventBusValue.MICROBIT_EVT_ANY)
    radio.setTransmitSerialNumber(true)
    led.plotBarGraph(0, 250, true)
})
input.onButtonPressed(Button.A, function on_button_pressed_a() {
    turtle.turnLeft()
})
input.onButtonPressed(Button.AB, function on_button_pressed_ab() {
    turtle.setBrightness(0)
})
input.onButtonPressed(Button.B, function on_button_pressed_b() {
    turtle.turnRight()
})
input.onGesture(Gesture.Shake, function on_gesture_shake() {
    
})
function penDown() {
    turtle.pen(TurtlePenMode.Down)
    if (input.soundLevel() < 90) {
        penUp()
        radio.sendNumber(90)
    } else {
        penDown()
    }
    
}

penDown()
basic.forever(function on_forever() {
    
})
