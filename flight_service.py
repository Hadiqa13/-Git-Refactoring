# flight_service.py

import sqlite3
def get_db_connection():
    conn = sqlite3.connect('travelbase_legacy.db')
    return conn, conn.cursor()

def calculate_price(base_price, tax_rate, airport_fee):
    tax = base_price * tax_rate
    return base_price + tax + airport_fee

def fetch_flights(query, params):
    conn, cursor = get_db_connection()
    cursor.execute(query, params)
    flights = cursor.fetchall()
    conn.close()
    return flights

def fetch_flight_by_id(flight_id):
    conn, cursor = get_db_connection()
    cursor.execute("SELECT * FROM flights WHERE id=?", (flight_id,))
    flight = cursor.fetchone()
    conn.close()
    return flight

# LEGACY CODE: DO NOT DEPLOY TO PRODUCTION
# This script handles basic flight searches but desperately needs refactoring.

def search_flights(origin, destination, date, flight_type):
    if flight_type == "domestic":
        base_price, tax_rate, airport_fee = 150.00, 0.08, 25.00
    elif flight_type == "international":
        base_price, tax_rate, airport_fee = 450.00, 0.15, 50.00
    else:
        raise ValueError("flight_type must be 'domestic' or 'international'")

    total_price = calculate_price(base_price, tax_rate, airport_fee)
    print(f"Searching {flight_type} flights from {origin} to {destination} on {date}")
    print(f"Estimated ticket price: ${total_price:.2f}")

    query = "SELECT * FROM flights WHERE origin=? AND dest=? AND date=? AND type=?"
    return fetch_flights(query, (origin, destination, date, flight_type))

def get_flight_by_id(flight_id):
    # Establish database connection
    conn, cursor = get_db_connection()
    
    # Fetch from database
    flight = fetch_flight_by_id(flight_id)
    
    conn.close()
    return flight