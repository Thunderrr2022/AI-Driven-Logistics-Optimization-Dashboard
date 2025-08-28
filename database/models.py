import pandas as pd
from datetime import datetime, timedelta
import random

class DeliveryData:
    """Model for delivery data"""
    
    def __init__(self):
        self.columns = [
            'delivery_id', 'customer_id', 'driver_id', 'pickup_location',
            'delivery_location', 'pickup_time', 'delivery_time', 'status',
            'distance_km', 'cost', 'weather_condition', 'traffic_level'
        ]
    
    def generate_sample_data(self, num_records=1000):
        """Generate sample delivery data"""
        data = []
        
        for i in range(num_records):
            delivery_date = datetime.now() - timedelta(days=random.randint(0, 30))
            pickup_time = delivery_date + timedelta(hours=random.randint(8, 18))
            delivery_time = pickup_time + timedelta(hours=random.randint(1, 4))
            
            # Random status with weighted probability
            status_options = ['completed', 'in_transit', 'delayed', 'failed']
            status_weights = [0.7, 0.15, 0.1, 0.05]
            status = random.choices(status_options, weights=status_weights)[0]
            
            # Calculate cost based on distance and status
            distance = random.uniform(5, 50)
            base_cost = distance * 2.5
            if status == 'delayed':
                base_cost *= 1.2
            elif status == 'failed':
                base_cost *= 1.5
            
            data.append({
                'delivery_id': f'DEL{i+1:04d}',
                'customer_id': f'CUST{random.randint(1, 100):03d}',
                'driver_id': f'DRIVER{random.randint(1, 20):02d}',
                'pickup_location': f'Location {random.randint(1, 50)}',
                'delivery_location': f'Location {random.randint(51, 100)}',
                'pickup_time': pickup_time,
                'delivery_time': delivery_time,
                'status': status,
                'distance_km': round(distance, 2),
                'cost': round(base_cost, 2),
                'weather_condition': random.choice(['sunny', 'rainy', 'cloudy', 'snowy']),
                'traffic_level': random.choice(['low', 'medium', 'high'])
            })
        
        return pd.DataFrame(data)

class CustomerFeedback:
    """Model for customer feedback data"""
    
    def __init__(self):
        self.columns = [
            'feedback_id', 'delivery_id', 'customer_id', 'nps_score',
            'csat_score', 'feedback_text', 'timestamp'
        ]
    
    def generate_sample_data(self, delivery_data, num_records=None):
        """Generate sample customer feedback data"""
        if num_records is None:
            num_records = len(delivery_data)
        
        data = []
        completed_deliveries = delivery_data[delivery_data['status'] == 'completed']
        
        for i, delivery in completed_deliveries.head(num_records).iterrows():
            # Generate NPS score (0-10)
            nps_score = random.choices(
                [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
                weights=[0.02, 0.03, 0.05, 0.08, 0.1, 0.15, 0.2, 0.15, 0.1, 0.08, 0.04]
            )[0]
            
            # Generate CSAT score (1-5)
            csat_score = random.choices(
                [1, 2, 3, 4, 5],
                weights=[0.05, 0.1, 0.2, 0.4, 0.25]
            )[0]
            
            feedback_texts = [
                "Great service, on time delivery!",
                "Package arrived in perfect condition",
                "Driver was very professional",
                "Slightly delayed but good overall",
                "Excellent experience",
                "Could be faster",
                "Very satisfied with the service",
                "Good communication throughout",
                "Will use again",
                "Room for improvement"
            ]
            
            data.append({
                'feedback_id': f'FB{i+1:04d}',
                'delivery_id': delivery['delivery_id'],
                'customer_id': delivery['customer_id'],
                'nps_score': nps_score,
                'csat_score': csat_score,
                'feedback_text': random.choice(feedback_texts),
                'timestamp': delivery['delivery_time'] + timedelta(hours=random.randint(1, 24))
            })
        
        return pd.DataFrame(data)

class RouteData:
    """Model for route optimization data"""
    
    def __init__(self):
        self.columns = [
            'route_id', 'driver_id', 'start_location', 'end_location',
            'waypoints', 'total_distance', 'estimated_time', 'actual_time',
            'fuel_cost', 'efficiency_score'
        ]
    
    def generate_sample_data(self, num_routes=200):
        """Generate sample route data"""
        data = []
        
        for i in range(num_routes):
            route_date = datetime.now() - timedelta(days=random.randint(0, 30))
            estimated_time = random.randint(30, 180)  # minutes
            actual_time = estimated_time + random.randint(-20, 30)
            
            # Calculate efficiency score based on time difference
            time_diff = abs(actual_time - estimated_time)
            efficiency_score = max(0, 100 - (time_diff * 2))
            
            data.append({
                'route_id': f'ROUTE{i+1:04d}',
                'driver_id': f'DRIVER{random.randint(1, 20):02d}',
                'start_location': f'Location {random.randint(1, 50)}',
                'end_location': f'Location {random.randint(51, 100)}',
                'waypoints': f'Location {random.randint(101, 150)}, Location {random.randint(151, 200)}',
                'total_distance': round(random.uniform(10, 100), 2),
                'estimated_time': estimated_time,
                'actual_time': actual_time,
                'fuel_cost': round(random.uniform(20, 150), 2),
                'efficiency_score': round(efficiency_score, 2)
            })
        
        return pd.DataFrame(data)
