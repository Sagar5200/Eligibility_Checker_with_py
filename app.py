from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Your core eligibility logic, encapsulated in a function


def check_loan_eligibility(income, credit):
    # Normalize inputs to lowercase/strip spaces
    income = income.lower().strip()
    credit = credit.lower().strip()

    # Convert string input to actual boolean values
    high_income = income in ('yes', 'true', 'y', 't')
    good_credit = credit in ('yes', 'true', 'y', 't')

    # Check the combined condition
    if high_income and good_credit:
        return {
            "eligible": True,
            "message": "✅ Congratulations! You are Eligible for the loan.",
            "missing": []
        }
    else:
        missing_requirements = []
        if not high_income:
            missing_requirements.append("High Income")
        if not good_credit:
            missing_requirements.append("Good Credit")

        return {
            "eligible": False,
            "message": "❌ Not eligible.",
            "missing": missing_requirements
        }

# Route 1: Serves the main HTML page


@app.route('/')
def index():
    return render_template('index.html')

# Route 2: Handles the eligibility check request from the browser


@app.route('/check', methods=['POST'])
def check():
    # Get JSON data sent from the JavaScript
    data = request.get_json()
    income_status = data.get('income', '')
    credit_status = data.get('credit', '')

    # Run the Python logic
    result = check_loan_eligibility(income_status, credit_status)

    # Return the result as JSON to the browser
    return jsonify(result)


if __name__ == '__main__':
    # Set debug=True for automatic reloading during development
    app.run(debug=True)
