import mysql.connector
from mysql.connector import Error
import pandas as pd
from config import db_config
from models import DeliveryData, CustomerFeedback, RouteData
import os

def create_database():
    """Create the logistics dashboard database"""
    try:
        # Connect without specifying database
        connection = mysql.connector.connect(
            host=db_config.host,
            port=db_config.port,
            user=db_config.user,
            password=db_config.password
        )
        
        if connection.is_connected():
            cursor = connection.cursor()
            
            # Create database
            cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_config.database}")
            print(f"Database '{db_config.database}' created successfully")
            
            cursor.close()
            connection.close()
            
    except Error as e:
        print(f"Error creating database: {e}")

def create_tables():
    """Create tables for the logistics dashboard"""
    try:
        connection = db_config.get_connection()
        
        if connection and connection.is_connected():
            cursor = connection.cursor()
            
            # Create deliveries table
            deliveries_table = """
            CREATE TABLE IF NOT EXISTS deliveries (
                delivery_id VARCHAR(20) PRIMARY KEY,
                customer_id VARCHAR(20),
                driver_id VARCHAR(20),
                pickup_location VARCHAR(100),
                delivery_location VARCHAR(100),
                pickup_time DATETIME,
                delivery_time DATETIME,
                status VARCHAR(20),
                distance_km DECIMAL(8,2),
                cost DECIMAL(10,2),
                weather_condition VARCHAR(20),
                traffic_level VARCHAR(20),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
            
            # Create customer_feedback table
            feedback_table = """
            CREATE TABLE IF NOT EXISTS customer_feedback (
                feedback_id VARCHAR(20) PRIMARY KEY,
                delivery_id VARCHAR(20),
                customer_id VARCHAR(20),
                nps_score INT,
                csat_score INT,
                feedback_text TEXT,
                timestamp DATETIME,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (delivery_id) REFERENCES deliveries(delivery_id)
            )
            """
            
            # Create routes table
            routes_table = """
            CREATE TABLE IF NOT EXISTS routes (
                route_id VARCHAR(20) PRIMARY KEY,
                driver_id VARCHAR(20),
                start_location VARCHAR(100),
                end_location VARCHAR(100),
                waypoints TEXT,
                total_distance DECIMAL(8,2),
                estimated_time INT,
                actual_time INT,
                fuel_cost DECIMAL(10,2),
                efficiency_score DECIMAL(5,2),
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """
            
            # Execute table creation
            cursor.execute(deliveries_table)
            cursor.execute(feedback_table)
            cursor.execute(routes_table)
            
            print("Tables created successfully")
            
            cursor.close()
            connection.close()
            
    except Error as e:
        print(f"Error creating tables: {e}")

def insert_sample_data():
    """Insert sample data into the database"""
    try:
        connection = db_config.get_connection()
        
        if connection and connection.is_connected():
            cursor = connection.cursor()
            
            # Generate sample data
            print("Generating sample data...")
            delivery_model = DeliveryData()
            feedback_model = CustomerFeedback()
            route_model = RouteData()
            
            deliveries_df = delivery_model.generate_sample_data(500)
            feedback_df = feedback_model.generate_sample_data(deliveries_df, 300)
            routes_df = route_model.generate_sample_data(150)
            
            # Insert deliveries data
            print("Inserting delivery data...")
            for _, row in deliveries_df.iterrows():
                query = """
                INSERT IGNORE INTO deliveries 
                (delivery_id, customer_id, driver_id, pickup_location, delivery_location,
                 pickup_time, delivery_time, status, distance_km, cost, weather_condition, traffic_level)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                values = (
                    row['delivery_id'], row['customer_id'], row['driver_id'],
                    row['pickup_location'], row['delivery_location'],
                    row['pickup_time'], row['delivery_time'], row['status'],
                    row['distance_km'], row['cost'], row['weather_condition'], row['traffic_level']
                )
                cursor.execute(query, values)
            
            # Insert feedback data
            print("Inserting feedback data...")
            for _, row in feedback_df.iterrows():
                query = """
                INSERT IGNORE INTO customer_feedback 
                (feedback_id, delivery_id, customer_id, nps_score, csat_score, feedback_text, timestamp)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                """
                values = (
                    row['feedback_id'], row['delivery_id'], row['customer_id'],
                    row['nps_score'], row['csat_score'], row['feedback_text'], row['timestamp']
                )
                cursor.execute(query, values)
            
            # Insert routes data
            print("Inserting route data...")
            for _, row in routes_df.iterrows():
                query = """
                INSERT IGNORE INTO routes 
                (route_id, driver_id, start_location, end_location, waypoints,
                 total_distance, estimated_time, actual_time, fuel_cost, efficiency_score)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                """
                values = (
                    row['route_id'], row['driver_id'], row['start_location'],
                    row['end_location'], row['waypoints'], row['total_distance'],
                    row['estimated_time'], row['actual_time'], row['fuel_cost'], row['efficiency_score']
                )
                cursor.execute(query, values)
            
            connection.commit()
            print("Sample data inserted successfully")
            
            cursor.close()
            connection.close()
            
    except Error as e:
        print(f"Error inserting sample data: {e}")

def main():
    """Main setup function"""
    print("Setting up Logistics Dashboard Database...")
    
    # Create database
    create_database()
    
    # Create tables
    create_tables()
    
    # Insert sample data
    insert_sample_data()
    
    print("Database setup completed successfully!")

if __name__ == "__main__":
    main()
