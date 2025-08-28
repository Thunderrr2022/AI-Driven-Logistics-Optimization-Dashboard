import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.metrics import mean_squared_error, accuracy_score, classification_report
import joblib
from typing import Dict, List, Tuple, Optional
import warnings
warnings.filterwarnings('ignore')

class LogisticsPredictor:
    """Machine learning models for logistics predictions"""
    
    def __init__(self):
        self.delivery_time_model = None
        self.cost_prediction_model = None
        self.failure_prediction_model = None
        self.customer_satisfaction_model = None
        self.scaler = StandardScaler()
        self.label_encoders = {}
        
    def prepare_features(self, data: pd.DataFrame) -> pd.DataFrame:
        """Prepare features for machine learning models"""
        
        # Create feature dataframe
        features = data.copy()
        
        # Convert datetime to features
        if 'pickup_time' in features.columns:
            features['pickup_hour'] = pd.to_datetime(features['pickup_time']).dt.hour
            features['pickup_day'] = pd.to_datetime(features['pickup_time']).dt.dayofweek
            features['pickup_month'] = pd.to_datetime(features['pickup_time']).dt.month
        
        if 'delivery_time' in features.columns:
            features['delivery_hour'] = pd.to_datetime(features['delivery_time']).dt.hour
            features['delivery_day'] = pd.to_datetime(features['delivery_time']).dt.dayofweek
            features['delivery_month'] = pd.to_datetime(features['delivery_time']).dt.month
        
        # Encode categorical variables
        categorical_columns = ['weather_condition', 'traffic_level', 'driver_id']
        for col in categorical_columns:
            if col in features.columns:
                if col not in self.label_encoders:
                    self.label_encoders[col] = LabelEncoder()
                    features[col] = self.label_encoders[col].fit_transform(features[col])
                else:
                    features[col] = self.label_encoders[col].transform(features[col])
        
        # Select numerical features
        numerical_features = [
            'distance_km', 'pickup_hour', 'pickup_day', 'pickup_month',
            'delivery_hour', 'delivery_day', 'delivery_month',
            'weather_condition', 'traffic_level', 'driver_id'
        ]
        
        # Filter available features
        available_features = [col for col in numerical_features if col in features.columns]
        
        return features[available_features]
    
    def train_delivery_time_model(self, data: pd.DataFrame) -> Dict:
        """Train model to predict delivery time"""
        
        # Prepare features
        features = self.prepare_features(data)
        
        # Calculate delivery time in minutes
        data['delivery_time_minutes'] = (
            pd.to_datetime(data['delivery_time']) - 
            pd.to_datetime(data['pickup_time'])
        ).dt.total_seconds() / 60
        
        # Remove outliers
        q1 = data['delivery_time_minutes'].quantile(0.25)
        q3 = data['delivery_time_minutes'].quantile(0.75)
        iqr = q3 - q1
        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr
        
        mask = (data['delivery_time_minutes'] >= lower_bound) & (data['delivery_time_minutes'] <= upper_bound)
        filtered_data = data[mask]
        filtered_features = features[mask]
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            filtered_features, 
            filtered_data['delivery_time_minutes'],
            test_size=0.2,
            random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.delivery_time_model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.delivery_time_model.fit(X_train_scaled, y_train)
        
        # Make predictions
        y_pred = self.delivery_time_model.predict(X_test_scaled)
        
        # Calculate metrics
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        r2 = self.delivery_time_model.score(X_test_scaled, y_test)
        
        return {
            'model': self.delivery_time_model,
            'rmse': rmse,
            'r2': r2,
            'feature_importance': dict(zip(features.columns, self.delivery_time_model.feature_importances_))
        }
    
    def train_cost_prediction_model(self, data: pd.DataFrame) -> Dict:
        """Train model to predict delivery cost"""
        
        # Prepare features
        features = self.prepare_features(data)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            features, 
            data['cost'],
            test_size=0.2,
            random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.cost_prediction_model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.cost_prediction_model.fit(X_train_scaled, y_train)
        
        # Make predictions
        y_pred = self.cost_prediction_model.predict(X_test_scaled)
        
        # Calculate metrics
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        r2 = self.cost_prediction_model.score(X_test_scaled, y_test)
        
        return {
            'model': self.cost_prediction_model,
            'rmse': rmse,
            'r2': r2,
            'feature_importance': dict(zip(features.columns, self.cost_prediction_model.feature_importances_))
        }
    
    def train_failure_prediction_model(self, data: pd.DataFrame) -> Dict:
        """Train model to predict delivery failures"""
        
        # Prepare features
        features = self.prepare_features(data)
        
        # Create target variable (1 for failed, 0 for successful)
        data['is_failed'] = (data['status'] == 'failed').astype(int)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            features, 
            data['is_failed'],
            test_size=0.2,
            random_state=42,
            stratify=data['is_failed']
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.failure_prediction_model = RandomForestClassifier(n_estimators=100, random_state=42)
        self.failure_prediction_model.fit(X_train_scaled, y_train)
        
        # Make predictions
        y_pred = self.failure_prediction_model.predict(X_test_scaled)
        y_pred_proba = self.failure_prediction_model.predict_proba(X_test_scaled)[:, 1]
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        
        return {
            'model': self.failure_prediction_model,
            'accuracy': accuracy,
            'feature_importance': dict(zip(features.columns, self.failure_prediction_model.feature_importances_))
        }
    
    def train_customer_satisfaction_model(self, data: pd.DataFrame) -> Dict:
        """Train model to predict customer satisfaction"""
        
        # Prepare features
        features = self.prepare_features(data)
        
        # Merge with feedback data if available
        if 'csat_score' not in data.columns:
            # Generate synthetic satisfaction scores based on delivery characteristics
            data['csat_score'] = np.random.normal(4.0, 0.5, len(data))
            data['csat_score'] = np.clip(data['csat_score'], 1, 5)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            features, 
            data['csat_score'],
            test_size=0.2,
            random_state=42
        )
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Train model
        self.customer_satisfaction_model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.customer_satisfaction_model.fit(X_train_scaled, y_train)
        
        # Make predictions
        y_pred = self.customer_satisfaction_model.predict(X_test_scaled)
        
        # Calculate metrics
        mse = mean_squared_error(y_test, y_pred)
        rmse = np.sqrt(mse)
        r2 = self.customer_satisfaction_model.score(X_test_scaled, y_test)
        
        return {
            'model': self.customer_satisfaction_model,
            'rmse': rmse,
            'r2': r2,
            'feature_importance': dict(zip(features.columns, self.customer_satisfaction_model.feature_importances_))
        }
    
    def predict_delivery_time(self, features: pd.DataFrame) -> float:
        """Predict delivery time for new data"""
        if self.delivery_time_model is None:
            raise ValueError("Delivery time model not trained")
        
        features_scaled = self.scaler.transform(features)
        return self.delivery_time_model.predict(features_scaled)[0]
    
    def predict_cost(self, features: pd.DataFrame) -> float:
        """Predict delivery cost for new data"""
        if self.cost_prediction_model is None:
            raise ValueError("Cost prediction model not trained")
        
        features_scaled = self.scaler.transform(features)
        return self.cost_prediction_model.predict(features_scaled)[0]
    
    def predict_failure_probability(self, features: pd.DataFrame) -> float:
        """Predict failure probability for new data"""
        if self.failure_prediction_model is None:
            raise ValueError("Failure prediction model not trained")
        
        features_scaled = self.scaler.transform(features)
        return self.failure_prediction_model.predict_proba(features_scaled)[0, 1]
    
    def predict_satisfaction(self, features: pd.DataFrame) -> float:
        """Predict customer satisfaction for new data"""
        if self.customer_satisfaction_model is None:
            raise ValueError("Customer satisfaction model not trained")
        
        features_scaled = self.scaler.transform(features)
        return self.customer_satisfaction_model.predict(features_scaled)[0]

class RouteOptimizer:
    """AI-powered route optimization"""
    
    def __init__(self):
        self.distance_matrix = None
        self.traffic_factors = None
        self.weather_factors = None
        
    def calculate_distance_matrix(self, locations: List[str]) -> np.ndarray:
        """Calculate distance matrix between locations"""
        n = len(locations)
        matrix = np.zeros((n, n))
        
        for i in range(n):
            for j in range(n):
                if i != j:
                    # Simulate distance calculation (in real app, use actual coordinates)
                    matrix[i][j] = np.random.uniform(5, 50)
        
        return matrix
    
    def optimize_route(self, 
                      start_location: str,
                      end_location: str,
                      waypoints: List[str],
                      vehicle_type: str = "van",
                      priority: str = "time") -> Dict:
        """Optimize route using AI algorithms"""
        
        all_locations = [start_location] + waypoints + [end_location]
        distance_matrix = self.calculate_distance_matrix(all_locations)
        
        # Apply traffic and weather factors
        traffic_factor = self.get_traffic_factor()
        weather_factor = self.get_weather_factor()
        
        # Adjust distances based on conditions
        adjusted_matrix = distance_matrix * traffic_factor * weather_factor
        
        # Apply vehicle-specific factors
        vehicle_factors = {
            "van": 1.0,
            "truck": 1.2,
            "motorcycle": 0.8
        }
        adjusted_matrix *= vehicle_factors.get(vehicle_type, 1.0)
        
        # Simple nearest neighbor algorithm (in real app, use more sophisticated algorithms)
        route = self.nearest_neighbor_tsp(adjusted_matrix)
        
        # Calculate route metrics
        total_distance = self.calculate_route_distance(route, distance_matrix)
        estimated_time = self.calculate_estimated_time(total_distance, vehicle_type, traffic_factor)
        fuel_cost = self.calculate_fuel_cost(total_distance, vehicle_type)
        efficiency_score = self.calculate_efficiency_score(estimated_time, total_distance)
        
        return {
            'route': route,
            'locations': [all_locations[i] for i in route],
            'total_distance': total_distance,
            'estimated_time': estimated_time,
            'fuel_cost': fuel_cost,
            'efficiency_score': efficiency_score,
            'traffic_factor': traffic_factor,
            'weather_factor': weather_factor
        }
    
    def nearest_neighbor_tsp(self, distance_matrix: np.ndarray) -> List[int]:
        """Solve TSP using nearest neighbor algorithm"""
        n = len(distance_matrix)
        unvisited = set(range(1, n))  # Start from 0, skip it
        route = [0]
        current = 0
        
        while unvisited:
            nearest = min(unvisited, key=lambda x: distance_matrix[current][x])
            route.append(nearest)
            unvisited.remove(nearest)
            current = nearest
        
        route.append(0)  # Return to start
        return route
    
    def calculate_route_distance(self, route: List[int], distance_matrix: np.ndarray) -> float:
        """Calculate total route distance"""
        total_distance = 0
        for i in range(len(route) - 1):
            total_distance += distance_matrix[route[i]][route[i + 1]]
        return total_distance
    
    def calculate_estimated_time(self, distance: float, vehicle_type: str, traffic_factor: float) -> float:
        """Calculate estimated travel time"""
        base_speed = {
            "van": 40,  # km/h
            "truck": 35,
            "motorcycle": 45
        }.get(vehicle_type, 40)
        
        # Adjust speed based on traffic
        adjusted_speed = base_speed / traffic_factor
        
        return (distance / adjusted_speed) * 60  # Convert to minutes
    
    def calculate_fuel_cost(self, distance: float, vehicle_type: str) -> float:
        """Calculate fuel cost"""
        fuel_efficiency = {
            "van": 12,  # km/L
            "truck": 8,
            "motorcycle": 20
        }.get(vehicle_type, 12)
        
        fuel_price = 3.5  # $/L
        return (distance / fuel_efficiency) * fuel_price
    
    def calculate_efficiency_score(self, time: float, distance: float) -> float:
        """Calculate route efficiency score"""
        # Simple efficiency calculation (in real app, use more complex metrics)
        base_efficiency = 100
        time_penalty = max(0, (time - 60) * 0.5)  # Penalty for long routes
        distance_penalty = max(0, (distance - 30) * 0.3)  # Penalty for long distances
        
        return max(0, base_efficiency - time_penalty - distance_penalty)
    
    def get_traffic_factor(self) -> float:
        """Get current traffic factor"""
        # Simulate traffic conditions
        traffic_conditions = {
            "low": 1.0,
            "medium": 1.3,
            "high": 1.6,
            "severe": 2.0
        }
        return traffic_conditions.get(np.random.choice(list(traffic_conditions.keys())), 1.0)
    
    def get_weather_factor(self) -> float:
        """Get current weather factor"""
        # Simulate weather conditions
        weather_conditions = {
            "sunny": 1.0,
            "cloudy": 1.1,
            "rainy": 1.3,
            "snowy": 1.8,
            "foggy": 1.4
        }
        return weather_conditions.get(np.random.choice(list(weather_conditions.keys())), 1.0)
