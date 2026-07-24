import sqlite3
import os

def init_db():
    db_path = os.path.join(os.path.dirname(__file__), 'emergency_places.db')
    print(f"Creating/initializing database at: {db_path}")
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create emergency_places table
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS emergency_places (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        category TEXT NOT NULL,
        latitude REAL NOT NULL,
        longitude REAL NOT NULL,
        address TEXT NOT NULL,
        phone_number TEXT
    )
    ''')
    
    # Seed data
    places = [
        ("Central Sector Trauma Hospital", "Hospital", 28.6185, 77.2100, "Central Area, Sector 1", "+1-800-555-0101"),
        ("North Ridge General Clinic", "Hospital", 28.6280, 77.2180, "North Ridge Road, Sector 3", "+1-800-555-0102"),
        
        ("Central Sector Police Headquarters", "Police", 28.6140, 77.2040, "Main Square Street, Sector 1", "+1-800-555-0201"),
        ("North Ridge Security Post", "Police", 28.6230, 77.2210, "High Ground Ridge, Sector 3", "+1-800-555-0202"),
        
        ("Main Fire & Rescue HQ", "Fire Station", 28.6080, 77.1980, "West Ring Road, Sector 2", "+1-800-555-0301"),
        ("East Side Water Rescue Station", "Fire Station", 28.6010, 77.2290, "Riverbank Lane, Sector 4", "+1-800-555-0302"),
        
        ("Central Relief Camp & Shelter", "Shelter", 28.6050, 77.2020, "Stadium Ground, Sector 1", "Camp Manager Samira"),
        ("East River Evacuation School", "Shelter", 28.6110, 77.2250, "Primary School Campus, Sector 4", "Red Cross Desk"),
        
        ("Emergency Trauma Ambulance Depot", "Ambulance", 28.6160, 77.2120, "Hospital Annex Lane, Sector 1", "+1-800-555-0401"),
        
        ("Community Kitchen & Food Depot 1", "Food", 28.6090, 77.2050, "Panchayat Ground, Sector 1", "Volunteer Lead Raman"),
        ("Relief Rations Store 2", "Food", 28.6210, 77.2190, "North Market Warehouse, Sector 3", "Ration Desk"),
        
        ("Central Lifeline Pharmacy", "Pharmacy", 28.6175, 77.2095, "Main Bazaar, Sector 1", "+1-800-555-0501"),
        ("North Ridge Medic Store", "Pharmacy", 28.6260, 77.2170, "Near Clinic, Sector 3", "+1-800-555-0502"),
        
        ("Main Sector Fuel Outlet", "Fuel", 28.6120, 77.2010, "Highway Junction, Sector 2", "+1-800-555-0601"),
        
        ("Relief Camp ATM Hub", "ATM", 28.6045, 77.2015, "Inside Stadium Camp, Sector 1", "Offline Cash Dispensary")
    ]
    
    # Check if table already contains data, if empty, seed it
    cursor.execute("SELECT COUNT(*) FROM emergency_places")
    if cursor.fetchone()[0] == 0:
        cursor.executemany('''
        INSERT INTO emergency_places (name, category, latitude, longitude, address, phone_number)
        VALUES (?, ?, ?, ?, ?, ?)
        ''', places)
        conn.commit()
        print("Database seeded successfully with 15 initial places.")
    else:
        print("Database already contains data. Seeding skipped.")
        
    conn.close()

if __name__ == '__main__':
    init_db()
