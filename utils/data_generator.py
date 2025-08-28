import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import time
from typing import Dict, List, Tuple

class LogisticsDataGenerator:
    """Generate realistic logistics data for the dashboard"""
    
    def __init__(self):
        self.locations = [
            "Downtown Hub", "Airport Terminal", "Shopping Mall", "Business District",
            "Residential Area", "Industrial Zone", "University Campus", "Hospital",
            "Port Area", "Tech Park", "Suburban Center", "Warehouse A", "Warehouse B"
        ]
        
        self.weather_conditions = ["sunny", "rainy", "cloudy", "snowy", "foggy"]
        self.traffic_levels = ["low", "medium", "high", "severe"]
        self.delivery_statuses = ["pending", "in_transit", "out_for_delivery", "delivered", "failed"]
        
    def generate_real_time_delivery_data(self, num_deliveries: int = 50) -> pd.DataFrame:
        """Generate real-time delivery data"""
        
        data = []
        current_time = datetime.now()
        
        for i in range(num_deliveries):
            # Random delivery time within last 24 hours
            delivery_time = current_time - timedelta(
                hours=random.randint(0, 24),
                minutes=random.randint(0, 59)
            )
            
            # Random pickup time (1-4 hours before delivery)
            pickup_time = delivery_time - timedelta(hours=random.randint(1, 4))
            
            # Random distance and cost
            distance = random.uniform(5, 50)
            base_cost = distance * 2.5
            fuel_surcharge = random.uniform(0.1, 0.3)
            total_cost = base_cost * (1 + fuel_surcharge)
            
            # Status with realistic probabilities
            status_weights = [0.1, 0.3, 0.4, 0.15, 0.05]  # pending, in_transit, out_for_delivery, delivered, failed
            status = random.choices(self.delivery_statuses, weights=status_weights)[0]
            
            data.append({
                'delivery_id': f'DEL{current_time.strftime("%Y%m%d")}{i+1:04d}',
                'customer_id': f'CUST{random.randint(1, 1000):04d}',
                'driver_id': f'DRIVER{random.randint(1, 50):02d}',
                'pickup_location': random.choice(self.locations),
                'delivery_location': random.choice(self.locations),
                'pickup_time': pickup_time,
                'delivery_time': delivery_time,
                'status': status,
                'distance_km': round(distance, 2),
                'cost': round(total_cost, 2),
                'weather_condition': random.choice(self.weather_conditions),
                'traffic_level': random.choice(self.traffic_levels),
                'created_at': current_time
            })
        
        return pd.DataFrame(data)
    
    def generate_customer_feedback_data(self, delivery_data: pd.DataFrame) -> pd.DataFrame:
        """Generate customer feedback data based on delivery data"""
        
        data = []
        completed_deliveries = delivery_data[delivery_data['status'] == 'delivered']
        
        for _, delivery in completed_deliveries.iterrows():
            # Generate feedback with realistic patterns
            delivery_time_diff = (delivery['delivery_time'] - delivery['pickup_time']).total_seconds() / 3600
            distance = delivery['distance_km']
            
            # Base satisfaction score
            base_satisfaction = 4.0
            
            # Adjust based on delivery time (faster = better)
            if delivery_time_diff < 2:
                base_satisfaction += 0.5
            elif delivery_time_diff > 4:
                base_satisfaction -= 0.5
            
            # Adjust based on distance (shorter = better)
            if distance < 10:
                base_satisfaction += 0.2
            elif distance > 30:
                base_satisfaction -= 0.2
            
            # Add some randomness
            final_satisfaction = max(1, min(5, base_satisfaction + random.uniform(-0.5, 0.5)))
            
            # Generate NPS score (0-10)
            if final_satisfaction >= 4.5:
                nps_score = random.choices([9, 10], weights=[0.3, 0.7])[0]
            elif final_satisfaction >= 3.5:
                nps_score = random.choices([7, 8], weights=[0.4, 0.6])[0]
            else:
                nps_score = random.choices([0, 1, 2, 3, 4, 5, 6], weights=[0.1, 0.1, 0.1, 0.2, 0.2, 0.2, 0.1])[0]
            
            feedback_texts = [
                "Great service, on time delivery!",
                "Package arrived in perfect condition",
                "Driver was very professional and courteous",
                "Slightly delayed but good overall experience",
                "Excellent communication throughout the process",
                "Could be faster but satisfied with the service",
                "Very happy with the delivery experience",
                "Good service, will use again",
                "Room for improvement but acceptable",
                "Driver went above and beyond expectations"
            ]
            
            data.append({
                'feedback_id': f'FB{delivery["delivery_id"]}',
                'delivery_id': delivery['delivery_id'],
                'customer_id': delivery['customer_id'],
                'nps_score': nps_score,
                'csat_score': round(final_satisfaction),
                'feedback_text': random.choice(feedback_texts),
                'timestamp': delivery['delivery_time'] + timedelta(hours=random.randint(1, 6)),
                'created_at': datetime.now()
            })
        
        return pd.DataFrame(data)
    
    def generate_route_optimization_data(self, num_routes: int = 100) -> pd.DataFrame:
        """Generate route optimization data"""
        
        data = []
        current_time = datetime.now()
        
        for i in range(num_routes):
            # Generate route parameters
            start_location = random.choice(self.locations)
            end_location = random.choice([loc for loc in self.locations if loc != start_location])
            
            # Generate waypoints
            num_waypoints = random.randint(1, 5)
            waypoints = random.sample([loc for loc in self.locations if loc not in [start_location, end_location]], num_waypoints)
            
            # Calculate route metrics
            total_distance = random.uniform(10, 100)
            estimated_time = total_distance * random.uniform(1.5, 2.5)  # minutes per km
            actual_time = estimated_time + random.uniform(-10, 20)  # some variation
            
            # Calculate efficiency score
            time_diff = abs(actual_time - estimated_time)
            efficiency_score = max(0, 100 - (time_diff * 2))
            
            # Calculate fuel cost
            fuel_efficiency = random.uniform(8, 15)  # km/L
            fuel_price = random.uniform(3.0, 4.5)  # $/L
            fuel_cost = (total_distance / fuel_efficiency) * fuel_price
            
            data.append({
                'route_id': f'ROUTE{current_time.strftime("%Y%m%d")}{i+1:04d}',
                'driver_id': f'DRIVER{random.randint(1, 50):02d}',
                'start_location': start_location,
                'end_location': end_location,
                'waypoints': ', '.join(waypoints),
                'total_distance': round(total_distance, 2),
                'estimated_time': round(estimated_time),
                'actual_time': round(actual_time),
                'fuel_cost': round(fuel_cost, 2),
                'efficiency_score': round(efficiency_score, 2),
                'created_at': current_time
            })
        
        return pd.DataFrame(data)
    
    def generate_kpi_metrics(self, delivery_data: pd.DataFrame, feedback_data: pd.DataFrame) -> Dict:
        """Calculate KPI metrics from data"""
        
        # NPS Score
        nps_scores = feedback_data['nps_score'].values
        promoters = len(nps_scores[nps_scores >= 9])
        detractors = len(nps_scores[nps_scores <= 6])
        total_responses = len(nps_scores)
        nps_score = ((promoters - detractors) / total_responses * 100) if total_responses > 0 else 0
        
        # CSAT Score
        csat_score = feedback_data['csat_score'].mean()
        
        # On-time delivery percentage
        total_deliveries = len(delivery_data)
        on_time_deliveries = len(delivery_data[delivery_data['status'] == 'delivered'])
        on_time_percentage = (on_time_deliveries / total_deliveries * 100) if total_deliveries > 0 else 0
        
        # Average cost per delivery
        avg_cost = delivery_data['cost'].mean()
        
        # CSAT distribution
        csat_distribution = feedback_data['csat_score'].value_counts().sort_index()
        csat_data = [csat_distribution.get(i, 0) for i in range(1, 6)]
        
        # Delivery status distribution
        status_distribution = delivery_data['status'].value_counts()
        
        # Cost trend data (last 7 days)
        delivery_data['date'] = pd.to_datetime(delivery_data['delivery_time']).dt.date
        cost_trend = delivery_data.groupby('date')['cost'].mean().reset_index()
        cost_trend['date'] = pd.to_datetime(cost_trend['date'])
        
        return {
            'nps_score': round(nps_score, 1),
            'csat_score': round(csat_score, 1),
            'on_time_percentage': round(on_time_percentage, 1),
            'avg_cost': round(avg_cost, 2),
            'csat_data': csat_data,
            'status_data': status_distribution.to_dict(),
            'cost_data': {
                'date': cost_trend['date'].dt.strftime('%Y-%m-%d').tolist(),
                'cost': cost_trend['cost'].round(2).tolist()
            }
        }
    
    def generate_real_time_updates(self) -> Dict:
        """Generate real-time updates for the dashboard"""
        
        current_time = datetime.now()
        
        # Simulate real-time delivery updates
        active_deliveries = random.randint(10, 50)
        completed_today = random.randint(100, 300)
        failed_deliveries = random.randint(1, 10)
        
        # Weather and traffic updates
        weather = random.choice(self.weather_conditions)
        traffic = random.choice(self.traffic_levels)
        fuel_price = round(random.uniform(3.0, 4.5), 2)
        
        return {
            'timestamp': current_time,
            'active_deliveries': active_deliveries,
            'completed_today': completed_today,
            'failed_deliveries': failed_deliveries,
            'weather': weather,
            'traffic': traffic,
            'fuel_price': fuel_price,
            'system_status': 'operational'
        }

class DataSimulator:
    """Simulate real-time data updates"""
    
    def __init__(self, data_generator: LogisticsDataGenerator):
        self.data_generator = data_generator
        self.is_running = False
    
    def start_simulation(self, update_interval: int = 30):
        """Start real-time data simulation"""
        self.is_running = True
        
        while self.is_running:
            # Generate new data
            new_deliveries = self.data_generator.generate_real_time_delivery_data(10)
            new_feedback = self.data_generator.generate_customer_feedback_data(new_deliveries)
            new_routes = self.data_generator.generate_route_optimization_data(5)
            
            # Update metrics
            kpi_metrics = self.data_generator.generate_kpi_metrics(new_deliveries, new_feedback)
            real_time_updates = self.data_generator.generate_real_time_updates()
            
            # Yield the data (in a real application, this would be sent to a database or message queue)
            yield {
                'deliveries': new_deliveries,
                'feedback': new_feedback,
                'routes': new_routes,
                'kpi_metrics': kpi_metrics,
                'real_time_updates': real_time_updates
            }
            
            time.sleep(update_interval)
    
    def stop_simulation(self):
        """Stop the simulation"""
        self.is_running = False
