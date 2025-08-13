from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from datetime import datetime, timedelta

app = Flask(__name__)
client = MongoClient("mongodb+srv://neuwinmanasseh95:curiosity2007@cluster0.2mkltv4.mongodb.net/")
db = client.manassweb
members = db.loginweb

@app.route('/')
def dashboard():
    total = members.count_documents({})
    upcoming = members.count_documents({"renewal_date": {"$gte": datetime.today().strftime('%Y-%m-%d')}})
    return render_template('dashboard.html', total=total, upcoming=upcoming)

@app.route('/members')
def member_list():
    all_members = list(members.find())
    return render_template('members.html', members=all_members)

@app.route('/renew', methods=['GET', 'POST'])
def renew():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        renewal_date = request.form['renewal_date']
        members.insert_one({
            "name": name,
            "email": email,
            "renewal_date": renewal_date,
            "reminder_sent": False
        })
        return redirect('/members')
    return render_template('renew.html')

@app.route('/reminders')
def reminders():
    today = datetime.today().strftime('%Y-%m-%d')
    due_members = list(members.find({"renewal_date": {"$lte": today}, "reminder_sent": False}))
    for member in due_members:
        # Simulate sending reminder
        members.update_one({"_id": member["_id"]}, {"$set": {"reminder_sent": True}})
    return render_template('reminders.html', reminders=due_members)

if __name__ == '__main__':
    app.run(debug=True)
