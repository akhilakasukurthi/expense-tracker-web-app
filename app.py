from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('expenses.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS expenses
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  title TEXT,
                  amount REAL,
                  category TEXT)''')
    conn.close()

@app.route('/')
def index():
    conn = sqlite3.connect('expenses.db')
    data = conn.execute("SELECT * FROM expenses").fetchall()
    total = conn.execute("SELECT SUM(amount) FROM expenses").fetchone()[0]
    conn.close()
    return render_template('index.html', expenses=data, total=total)

@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    amount = request.form['amount']
    category = request.form['category']

    conn = sqlite3.connect('expenses.db')
    conn.execute("INSERT INTO expenses (title, amount, category) VALUES (?, ?, ?)",
                 (title, amount, category))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)