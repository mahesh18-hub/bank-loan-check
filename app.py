from flask import Flask, render_template, request

app = Flask(__name__)

def check_eligibility(age, salary, credit_score):
    if age < 21:
        return "❌ Not Eligible: Age must be at least 21."
    elif salary < 25000:
        return "❌ Not Eligible: Salary must be at least ₹25,000."
    elif credit_score < 650:
        return "❌ Not Eligible: Credit score must be at least 650."
    else:
        return "✅ Eligible for Loan!"

@app.route("/", methods=["GET", "POST"])
def home():
    result = ""
    if request.method == "POST":
        try:
            age = int(request.form["age"])
            salary = float(request.form["salary"])
            credit_score = int(request.form["credit_score"])

            result = check_eligibility(age, salary, credit_score)
        except:
            result = "❌ Invalid input!"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(debug=True)