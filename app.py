from flask import Flask, render_template, request
import json, random, os

app = Flask(__name__)

def load_quotes():
    with open('quotes.json', 'r', encoding='utf-8') as f:
        return json.load(f)

@app.route('/', methods=['GET', 'POST'])
def index():
    quote = None
    if request.method == 'POST':
        mood = request.form.get('mood')
        quotes = load_quotes()
        matches = [q for q in quotes if mood in q['moods']]
        if matches:
            quote = random.choice(matches)
    return render_template('index.html', quote=quote)
    
if __name__ == '__main__':
    app.run(debug=True)
