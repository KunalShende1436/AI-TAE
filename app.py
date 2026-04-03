# app.py
from flask import Flask, render_template, request
from engine import TestExpertSystem

app = Flask(__name__)
expert = TestExpertSystem()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    data = request.form.get('requirements')
    cases = expert.generate(data)
    return render_template('index.html', test_cases=cases, original_text=data)

@app.route('/sample_form')
def sample_form():
    feature_text = request.args.get('feature', '')
    form_fields = expert.infer_form_fields(feature_text)
    return render_template('sample_form.html', feature_text=feature_text, form_fields=form_fields)

@app.route('/execute_test', methods=['POST'])
def execute():
    data = request.form.get('feature_text')
    cases = expert.generate(data)
    form_fields = expert.infer_form_fields(data)

    try:
        from automation import run_ai_tests
        auto_report = run_ai_tests(data, form_fields)
    except ModuleNotFoundError as ex:
        missing_module = str(ex).split("named ")[-1].strip("'\"")
        auto_report = [
            f"⚠️ Selenium dependency missing: {missing_module}.",
            "Install dependencies using: pip install selenium webdriver-manager"
        ]

    return render_template('index.html', test_cases=cases, auto_results=auto_report, original_text=data)

if __name__ == '__main__':
    app.run(debug=True)