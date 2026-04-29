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

def search_domestic_flights(origin, destination, date):
    # Establish database connection
    conn, cursor = get_db_connection()
    
    # Calculate pricing
    total_price = calculate_price(150.00, 0.08, 25.00)
    
    print(f"Searching domestic flights from {origin} to {destination} on {date}")
    print(f"Estimated ticket price: ${total_price:.2f}")
    
    # Fetch from database
    query = "SELECT * FROM flights WHERE origin=? AND dest=? AND date=? AND type='domestic'"
    flights = fetch_flights(query, (origin, destination, date))
    
    conn.close()
    return flights

def search_international_flights(origin, destination, date):
    # Establish database connection
    conn, cursor = get_db_connection()
    
    # Calculate pricing
    total_price = calculate_price(450.00, 0.15, 50.00)
    
    print(f"Searching international flights from {origin} to {destination} on {date}")
    print(f"Estimated ticket price: ${total_price:.2f}")
    
    # Fetch from database
    query = "SELECT * FROM flights WHERE origin=? AND dest=? AND date=? AND type='international'"
    flights = fetch_flights(query, (origin, destination, date))
    
    conn.close()
    return flights

def get_flight_by_id(flight_id):
    # Establish database connection
    conn, cursor = get_db_connection()
    
    # Fetch from database
    flight = fetch_flight_by_id(flight_id)
    
    conn.close()
    return flight