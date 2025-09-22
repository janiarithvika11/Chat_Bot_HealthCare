# app.py

from flask import Flask, request, render_template
from bot import get_pridected_value, getresponse

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    user_input = request.form['message']
    predicted_disease = get_pridected_value(user_input)
    bot_reply = getresponse(user_input)

    return f"<p><strong>Predicted Disease:</strong> {predicted_disease}</p><p>{bot_reply}</p>"

if __name__ == '__main__':
    app.run(debug=True)
