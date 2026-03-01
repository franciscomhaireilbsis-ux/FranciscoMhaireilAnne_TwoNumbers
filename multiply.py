from flask import Flask, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""

    if request.method == "POST":
        try:
            num1 = int(request.form["num1"])
            num2 = int(request.form["num2"])
            result = "The product is: " + str(num1 * num2)
        except:
            result = "Please enter valid numbers."

    return """
        <h2>Multiply Two Numbers</h2>

        <form method="post">
            Enter first number: <input name="num1" required><br><br>
            Enter second number: <input name="num2" required><br><br>
            <input type="submit" value="Calculate">
        </form>

        <h3>""" + result + """</h3>
    """

if __name__ == "__main__":
    app.run()