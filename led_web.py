from flask import Flask, render_template_string
import RPi.GPIO as GPIO

app = Flask(__name__)

LED1 = 17
LED2 = 27

GPIO.setmode(GPIO.BCM)
GPIO.setup(LED1, GPIO.OUT)
GPIO.setup(LED2, GPIO.OUT)

led1_state = False
led2_state = False

HTML = """
<h1>Raspberry Pi LED Control</h1>

<p>LED 1 is: <b>{{state1}}</b></p>
<a href="/toggle1"><button>Toggle LED 1</button></a>

<p>LED 2 is: <b>{{state2}}</b></p>
<a href="/toggle2"><button>Toggle LED 2</button></a>

"""

@app.route("/")
def home():
    return render_template_string(
        HTML,
        state1="ON" if led1_state else "OFF",
        state2="ON" if led2_state else "OFF"
    )

@app.route("/toggle1")
def toggle1():
    global led1_state
    led1_state = not led1_state
    GPIO.output(LED1, led1_state)

    return render_template_string(
        HTML,
        state1="ON" if led1_state else "OFF",
        state2="ON" if led2_state else "OFF"
    )

@app.route("/toggle2")
def toggle2():
    global led2_state
    led2_state = not led2_state
    GPIO.output(LED2, led2_state)

    return render_template_string(
        HTML,
        state1="ON" if led1_state else "OFF",
        state2="ON" if led2_state else "OFF"
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
