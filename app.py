from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def bmi_calculator():
    bmi = None
    category = ""

    if request.method == "POST":
        try:
            height = float(request.form["height"]) / 100  # convert cm to meters
            weight = float(request.form["weight"])
            bmi = round(weight / (height ** 2), 2)

            # Determine BMI Category
            if bmi < 18.5:
                category = "Underweight"
            elif 18.5 <= bmi < 24.9:
                category = "Normal"
            elif 25 <= bmi < 29.9:
                category = "Overweight"
            else:
                category = "Obese"

        except:
            category = "Invalid input. Please enter numbers only."

    return render_template("index.html", bmi=bmi, category=category)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
