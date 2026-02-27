from flask import Flask, render_template_string
import RPi.GPIO as GPIO

app = Flask(__name__)

LED = 17
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED, GPIO.OUT)

led_state = False

HTML = """
<h1>Raspberry Pi LED Control</h1>
<p>LED is: <b>{{state}}</b></p>
<a href="/toggle"><button>Toggle LED</button></a>
"""

@app.route("/")
def home():
    global led_state
    return render_template_string(HTML, state="ON" if led_state else "OFF")

@app.route("/toggle")
def toggle():
    global led_state
    led_state = not led_state
    GPIO.output(LED, led_state)
    return render_template_string(HTML, state="ON" if led_state else "OFF")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
