from flask import Flask, render_template, request

app = Flask(__name__)

# Simple rule-based "AI"
def ai_testing_assistant(input_text):
    suggestions = []

    if "login" in input_text.lower():
        suggestions.append("Test valid and invalid login credentials")
        suggestions.append("Check account lock after multiple failed attempts")
        suggestions.append("Security testing: SQL Injection")

    if "api" in input_text.lower():
        suggestions.append("Verify API response codes")
        suggestions.append("Test invalid payloads")
        suggestions.append("Performance test API under load")

    if "health" in input_text.lower():
        suggestions.append("Check data privacy and access control")
        suggestions.append("Verify audit logging")
        suggestions.append("Compliance testing (GDPR, patient safety)")

    if not suggestions:
        suggestions.append("Consider boundary value testing")
        suggestions.append("Think about negative scenarios")
        suggestions.append("Automation feasibility analysis")

    return suggestions

@app.route("/", methods=["GET", "POST"])
def index():
    suggestions = []
    if request.method == "POST":
        user_input = request.form["requirement"]
        suggestions = ai_testing_assistant(user_input)

    return render_template("index.html", suggestions=suggestions)

if __name__ == "__main__":
    app.run(debug=True)