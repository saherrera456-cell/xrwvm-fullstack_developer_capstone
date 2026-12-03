from flask import Flask, request, jsonify
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk

try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

app = Flask(__name__)
sia = SentimentIntensityAnalyzer()

@app.route('/analyze/<string:text>', methods=['GET'])
def analyze(text):
    scores = sia.polarity_scores(text)
    return jsonify(scores)

@app.route('/analyze', methods=['POST'])
def analyze_post():
    data = request.get_json()
    text = data.get('text', '')
    scores = sia.polarity_scores(text)
    return jsonify(scores)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5050, debug=True)
