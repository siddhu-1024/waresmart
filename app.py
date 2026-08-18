from flask import Flask, render_template
import sqlite3
import os

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('waresmart.db')
    conn.row_factory = sqlite3.Row
    return conn

# Ensure DB exists on startup
if not os.path.exists('waresmart.db'):
    from database import init_db
    init_db()

@app.route('/')
def dashboard():
    conn = get_db_connection()
    exceptions = conn.execute('SELECT * FROM exceptions WHERE status="Open"').fetchall()
    conn.close()
    return render_template('dashboard.html', exceptions=exceptions)

@app.route('/inventory')
def inventory():
    conn = get_db_connection()
    items = conn.execute('SELECT * FROM inventory').fetchall()
    conn.close()
    return render_template('inventory.html', items=items)

@app.route('/orders')
def orders():
    conn = get_db_connection()
    orders = conn.execute('SELECT * FROM orders').fetchall()
    conn.close()
    return render_template('orders.html', orders=orders)

@app.route('/allocation')
def allocation():
    return render_template('allocation.html')

@app.route('/picking')
def picking():
    conn = get_db_connection()
    tasks = conn.execute('SELECT * FROM picking_tasks').fetchall()
    conn.close()
    return render_template('picking.html', tasks=tasks)

@app.route('/packing')
def packing():
    conn = get_db_connection()
    stations = conn.execute('SELECT * FROM packing_stations').fetchall()
    conn.close()
    return render_template('packing.html', stations=stations)

@app.route('/quality')
def quality():
    conn = get_db_connection()
    checks = conn.execute('SELECT * FROM quality_checks').fetchall()
    conn.close()
    return render_template('quality.html', checks=checks)

@app.route('/exceptions')
def exceptions():
    conn = get_db_connection()
    exceptions_list = conn.execute('SELECT * FROM exceptions').fetchall()
    conn.close()
    return render_template('exceptions.html', exceptions=exceptions_list)

@app.route('/dispatch')
def dispatch():
    conn = get_db_connection()
    dispatches = conn.execute('SELECT * FROM dispatches').fetchall()
    conn.close()
    return render_template('dispatch.html', dispatches=dispatches)

@app.route('/analytics')
def analytics():
    return render_template('analytics.html')

if __name__ == '__main__':
    app.run(debug=True)