from flask import Flask, render_template, request
import matplotlib.pyplot as plt
import io
import base64

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    temp = float(request.form["temperature"])
    voltage = float(request.form["voltage"])
    current = float(request.form["current"])
    cycles = float(request.form["charge_cycles"])
    load = float(request.form["load"])

    # Battery Health Calculation Logic
    health = 100 - (temp * 0.15 + cycles * 0.01 + load * 0.1)

    if health > 80:
        reason = "High health because temperature, cycles, and load are low."
    elif health > 50:
        reason = "Medium health due to moderate battery usage."
    else:
        reason = "Low health due to high temperature, high cycles, or high load."

    # Visualization Data
    labels = ["Temperature", "Voltage", "Current", "Charge Cycles", "Load"]
    values = [temp, voltage, current, cycles, load]

    plt.figure()
    plt.bar(labels, values)
    plt.title("Battery Parameter Analysis")

    img = io.BytesIO()
    plt.savefig(img, format="png")
    img.seek(0)
    plot_url = base64.b64encode(img.getvalue()).decode()

    return render_template(
        "result.html",
        health=round(health, 2),
        reason=reason,
        plot_url=plot_url
    )

if __name__ == "__main__":
    app.run(debug=True)
