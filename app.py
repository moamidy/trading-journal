from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect('trades.db')
    conn.row_factory = sqlite3.Row
    return conn

with get_db() as conn:
    conn.execute('''
        CREATE TABLE IF NOT EXISTS trades (
            id INTEGER PRIMARY KEY,
            paire TEXT,
            type_trade TEXT,
            entree REAL,
            sortie REAL,
            montant REAL,
            strategie TEXT,
            emotion TEXT,
            respect_plan TEXT,
            date TEXT
        )
    ''')

@app.route('/')
def index():
    conn = get_db()
    trades = conn.execute('SELECT * FROM trades ORDER BY id DESC').fetchall()
    total_gain = 0
    wins = 0
    for t in trades:
        if t['type_trade'] == 'Achat':
            gain = (t['sortie'] - t['entree']) * t['montant']
        else:
            gain = (t['entree'] - t['sortie']) * t['montant']
        total_gain += gain
        if gain > 0:
            wins += 1
    win_rate = round((wins / len(trades) * 100), 1) if trades else 0
    return render_template('index.html', trades=trades, total_gain=round(total_gain, 2), win_rate=win_rate, total=len(trades))

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        data = (
            request.form['paire'],
            request.form['type_trade'],
            float(request.form['entree']),
            float(request.form['sortie']),
            float(request.form['montant']),
            request.form['strategie'],
            request.form['emotion'],
            request.form['respect_plan'],
            request.form['date']
        )
        conn = get_db()
        conn.execute('INSERT INTO trades (paire, type_trade, entree, sortie, montant, strategie, emotion, respect_plan, date) VALUES (?,?,?,?,?,?,?,?,?)', data)
        conn.commit()
        return redirect('/')
    return render_template('add.html')

@app.route('/delete/<int:trade_id>')
def delete(trade_id):
    conn = get_db()
    conn.execute('DELETE FROM trades WHERE id = ?', (trade_id,))
    conn.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)