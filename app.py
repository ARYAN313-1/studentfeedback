from flask import Flask, render_template, request, redirect
from pymongo import MongoClient

app = Flask(__name__)


MONGO_URI = "mongodb://localhost:27017"  
client = MongoClient(MONGO_URI)
db = client['feedback_db']
feedbacks = db['feedbacks']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    email = request.form['email']
    rating = int(request.form['rating'])
    message = request.form['message']

    # Save to MongoDB
    feedbacks.insert_one({
        'name': name,
        'email': email,
        'rating': rating,
        'message': message
    })

    return redirect('/thankyou')

@app.route('/thankyou')
def thankyou():
    return "<h2>✅ Thanks for your feedback!</h2><a href='/'>Go back</a>"

@app.route('/admin')
def admin():
    all_feedback = list(feedbacks.find())
    return render_template('all_feedback.html', feedbacks=all_feedback)

if __name__ == '__main__':
    app.run(debug=True)
