import sqlite3
import os

DB_FILE = 'waresmart.db'

def init_db():
    if os.path.exists(DB_FILE):
        os.remove(DB_FILE)

    conn = sqlite3.connect(DB_FILE)
    c = conn.cursor()

    # Create Tables
    c.execute('''CREATE TABLE inventory (sku TEXT PRIMARY KEY, product TEXT, category TEXT, zone TEXT, total_stock INTEGER, reserved_stock INTEGER, reorder_level INTEGER)''')
    c.execute('''CREATE TABLE orders (order_id TEXT PRIMARY KEY, priority TEXT, order_date TEXT, expected_delivery TEXT, status TEXT)''')
    c.execute('''CREATE TABLE order_items (id INTEGER PRIMARY KEY AUTOINCREMENT, order_id TEXT, sku TEXT, qty_required INTEGER)''')
    c.execute('''CREATE TABLE allocations (id INTEGER PRIMARY KEY AUTOINCREMENT, order_id TEXT, sku TEXT, qty_allocated INTEGER, status TEXT)''')
    c.execute('''CREATE TABLE picking_tasks (id INTEGER PRIMARY KEY AUTOINCREMENT, zone TEXT, orders_batched TEXT, status TEXT)''')
    c.execute('''CREATE TABLE packing_stations (station TEXT PRIMARY KEY, waiting INTEGER, active INTEGER, completed INTEGER, capacity INTEGER, utilization INTEGER)''')
    c.execute('''CREATE TABLE quality_checks (id INTEGER PRIMARY KEY AUTOINCREMENT, order_id TEXT, product TEXT, inspector TEXT, status TEXT)''')
    c.execute('''CREATE TABLE exceptions (id INTEGER PRIMARY KEY AUTOINCREMENT, severity TEXT, problem TEXT, impact TEXT, recommended_solution TEXT, status TEXT)''')
    c.execute('''CREATE TABLE dispatches (order_id TEXT PRIMARY KEY, destination TEXT, dispatch_time TEXT, expected_delivery TEXT, status TEXT)''')

    # Seed Inventory
    c.executemany("INSERT INTO inventory VALUES (?,?,?,?,?,?,?)", [
        ('SKU1001', 'Noise-Canceling Headphones', 'Electronics', 'Zone A', 7, 0, 20),
        ('SKU1002', 'Ergonomic Office Chair', 'Furniture', 'Zone B', 50, 5, 10),
        ('SKU1003', 'Mechanical Keyboard', 'Electronics', 'Zone A', 0, 0, 15),
        ('SKU1004', 'USB-C Fast Charger', 'Accessories', 'Zone C', 150, 20, 50),
        ('SKU1005', 'Bluetooth Speaker', 'Electronics', 'Zone A', 30, 2, 10)
    ])

    # Seed Orders & Items
    c.executemany("INSERT INTO orders VALUES (?,?,?,?,?)", [
        ('ORD2048', 'CRITICAL', '2026-08-18', '2026-08-18', 'Allocating'),
        ('ORD2049', 'NORMAL', '2026-08-18', '2026-08-22', 'Pending'),
        ('ORD2050', 'HIGH', '2026-08-17', '2026-08-19', 'Delayed'),
        ('ORD2051', 'MEDIUM', '2026-08-18', '2026-08-20', 'Picking')
    ])
    c.executemany("INSERT INTO order_items (order_id, sku, qty_required) VALUES (?,?,?)", [
        ('ORD2048', 'SKU1001', 10), ('ORD2049', 'SKU1002', 5),
        ('ORD2050', 'SKU1003', 1), ('ORD2051', 'SKU1004', 2), ('ORD2051', 'SKU1005', 1)
    ])

    # Seed Picking Tasks (Smart Batching Demo)
    c.executemany("INSERT INTO picking_tasks (zone, orders_batched, status) VALUES (?,?,?)", [
        ('Zone A', 'ORD2051, ORD2055, ORD2058', 'Assigned'),
        ('Zone B', 'ORD2049', 'Waiting')
    ])

    # Seed Packing Stations (Bottleneck Demo)
    c.executemany("INSERT INTO packing_stations VALUES (?,?,?,?,?,?)", [
        ('Station 01', 5, 1, 45, 20, 40),
        ('Station 02', 24, 2, 110, 25, 96),
        ('Station 03', 2, 1, 30, 20, 15)
    ])

    # Seed Quality Checks (Damage Demo)
    c.executemany("INSERT INTO quality_checks (order_id, product, inspector, status) VALUES (?,?,?,?)", [
        ('ORD2040', 'Wireless Mouse', 'Insp. John', 'Passed'),
        ('ORD2041', 'Bluetooth Headset', 'Insp. Sarah', 'Failed'),
        ('ORD2045', 'USB-C Fast Charger', 'Insp. Mike', 'Pending')
    ])

    # Seed Exceptions (The Core Decision Engine Data)
    c.executemany("INSERT INTO exceptions (severity, problem, impact, recommended_solution, status) VALUES (?,?,?,?,?)", [
        ('Critical', 'Inventory shortage for ORD2048 (Needs 10, Has 7)', 'Missed same-day delivery SLA', 'Allocate 7 units immediately. Trigger emergency replenishment for 3.', 'Open'),
        ('High', 'Packing Station 02 Overloaded (96% Utilization)', 'Packing delay of 45 mins', 'Route 8 waiting orders from Station 02 to Station 03.', 'Open'),
        ('Medium', 'Bluetooth Headset failed quality inspection (ORD2041)', 'Order ORD2041 delayed', 'Draft replacement unit from available inventory in Zone A.', 'Open')
    ])

    # Seed Dispatches
    c.executemany("INSERT INTO dispatches VALUES (?,?,?,?,?)", [
        ('ORD2030', 'New York, NY', '10:30 AM', 'Today', 'Delivered'),
        ('ORD2035', 'Austin, TX', '02:15 PM', 'Tomorrow', 'In Transit'),
        ('ORD2038', 'Chicago, IL', 'Pending', 'Today', 'Delayed')
    ])

    conn.commit()
    conn.close()

if __name__ == '__main__':
    init_db()
    print("Database initialized successfully.")