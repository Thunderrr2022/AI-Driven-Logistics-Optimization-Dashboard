#!/usr/bin/env python3
"""
Demo script for AI-Driven Logistics Optimization Dashboard
This script demonstrates the key features and capabilities of the dashboard.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
from utils.data_generator import LogisticsDataGenerator
from utils.ml_models import LogisticsPredictor, RouteOptimizer

def demo_data_generation():
    """Demonstrate data generation capabilities"""
    print("📊 Data Generation Demo")
    print("=" * 40)
    
    generator = LogisticsDataGenerator()
    
    # Generate sample data
    print("Generating delivery data...")
    delivery_data = generator.generate_real_time_delivery_data(50)
    print(f"✅ Generated {len(delivery_data)} delivery records")
    
    print("Generating customer feedback...")
    feedback_data = generator.generate_customer_feedback_data(delivery_data)
    print(f"✅ Generated {len(feedback_data)} feedback records")
    
    print("Generating route data...")
    route_data = generator.generate_route_optimization_data(25)
    print(f"✅ Generated {len(route_data)} route records")
    
    # Calculate KPI metrics
    print("Calculating KPI metrics...")
    kpi_metrics = generator.generate_kpi_metrics(delivery_data, feedback_data)
    print("✅ KPI metrics calculated")
    
    print(f"📈 NPS Score: {kpi_metrics['nps_score']}")
    print(f"😊 CSAT Score: {kpi_metrics['csat_score']}")
    print(f"⏰ On-time Delivery: {kpi_metrics['on_time_percentage']}%")
    print(f"💰 Average Cost: ${kpi_metrics['avg_cost']}")
    
    return delivery_data, feedback_data, route_data, kpi_metrics

def demo_machine_learning():
    """Demonstrate machine learning capabilities"""
    print("\n🤖 Machine Learning Demo")
    print("=" * 40)
    
    # Generate training data
    generator = LogisticsDataGenerator()
    training_data = generator.generate_real_time_delivery_data(200)
    
    # Initialize predictor
    predictor = LogisticsPredictor()
    
    print("Training delivery time prediction model...")
    try:
        time_model_results = predictor.train_delivery_time_model(training_data)
        print(f"✅ Delivery time model trained (R²: {time_model_results['r2']:.3f})")
    except Exception as e:
        print(f"⚠️  Delivery time model training failed: {e}")
    
    print("Training cost prediction model...")
    try:
        cost_model_results = predictor.train_cost_prediction_model(training_data)
        print(f"✅ Cost prediction model trained (R²: {cost_model_results['r2']:.3f})")
    except Exception as e:
        print(f"⚠️  Cost prediction model training failed: {e}")
    
    print("Training failure prediction model...")
    try:
        failure_model_results = predictor.train_failure_prediction_model(training_data)
        print(f"✅ Failure prediction model trained (Accuracy: {failure_model_results['accuracy']:.3f})")
    except Exception as e:
        print(f"⚠️  Failure prediction model training failed: {e}")
    
    return predictor

def demo_route_optimization():
    """Demonstrate route optimization capabilities"""
    print("\n🗺️  Route Optimization Demo")
    print("=" * 40)
    
    optimizer = RouteOptimizer()
    
    # Sample route optimization
    start_location = "Warehouse A"
    end_location = "Customer Zone B"
    waypoints = ["Downtown Hub", "Business District", "Shopping Center"]
    
    print(f"Optimizing route from {start_location} to {end_location}")
    print(f"Waypoints: {', '.join(waypoints)}")
    
    try:
        # Optimize for time
        time_route = optimizer.optimize_route(
            start_location=start_location,
            end_location=end_location,
            waypoints=waypoints,
            vehicle_type="van",
            priority="time"
        )
        
        print(f"✅ Time-optimized route:")
        print(f"   Total Distance: {time_route['total_distance']:.1f} km")
        print(f"   Estimated Time: {time_route['estimated_time']:.0f} minutes")
        print(f"   Fuel Cost: ${time_route['fuel_cost']:.2f}")
        print(f"   Efficiency Score: {time_route['efficiency_score']:.1f}%")
        
        # Optimize for cost
        cost_route = optimizer.optimize_route(
            start_location=start_location,
            end_location=end_location,
            waypoints=waypoints,
            vehicle_type="van",
            priority="cost"
        )
        
        print(f"\n💰 Cost-optimized route:")
        print(f"   Total Distance: {cost_route['total_distance']:.1f} km")
        print(f"   Estimated Time: {cost_route['estimated_time']:.0f} minutes")
        print(f"   Fuel Cost: ${cost_route['fuel_cost']:.2f}")
        print(f"   Efficiency Score: {cost_route['efficiency_score']:.1f}%")
        
    except Exception as e:
        print(f"⚠️  Route optimization failed: {e}")
    
    return optimizer

def demo_predictive_analytics():
    """Demonstrate predictive analytics capabilities"""
    print("\n🔮 Predictive Analytics Demo")
    print("=" * 40)
    
    # Generate sample data for predictions
    generator = LogisticsDataGenerator()
    historical_data = generator.generate_real_time_delivery_data(100)
    
    # Create sample new delivery for prediction
    new_delivery = pd.DataFrame([{
        'distance_km': 25.5,
        'pickup_hour': 14,
        'pickup_day': 2,  # Tuesday
        'pickup_month': 6,  # June
        'weather_condition': 0,  # sunny
        'traffic_level': 1,  # medium
        'driver_id': 5
    }])
    
    print("Sample new delivery for prediction:")
    print(f"   Distance: {new_delivery['distance_km'].iloc[0]} km")
    print(f"   Pickup Time: {new_delivery['pickup_hour'].iloc[0]}:00 on Tuesday")
    print(f"   Weather: Sunny")
    print(f"   Traffic: Medium")
    
    # Initialize predictor and train models
    predictor = LogisticsPredictor()
    
    try:
        # Train models
        predictor.train_delivery_time_model(historical_data)
        predictor.train_cost_prediction_model(historical_data)
        predictor.train_failure_prediction_model(historical_data)
        predictor.train_customer_satisfaction_model(historical_data)
        
        # Make predictions
        print("\n📊 Predictions:")
        
        delivery_time = predictor.predict_delivery_time(new_delivery)
        print(f"   Estimated Delivery Time: {delivery_time:.0f} minutes")
        
        cost = predictor.predict_cost(new_delivery)
        print(f"   Estimated Cost: ${cost:.2f}")
        
        failure_prob = predictor.predict_failure_probability(new_delivery)
        print(f"   Failure Probability: {failure_prob:.1%}")
        
        satisfaction = predictor.predict_satisfaction(new_delivery)
        print(f"   Predicted Customer Satisfaction: {satisfaction:.1f}/5")
        
    except Exception as e:
        print(f"⚠️  Predictive analytics failed: {e}")

def demo_real_time_updates():
    """Demonstrate real-time update capabilities"""
    print("\n⚡ Real-time Updates Demo")
    print("=" * 40)
    
    generator = LogisticsDataGenerator()
    
    print("Simulating real-time updates...")
    
    for i in range(3):
        updates = generator.generate_real_time_updates()
        
        print(f"\nUpdate {i+1}:")
        print(f"   Active Deliveries: {updates['active_deliveries']}")
        print(f"   Completed Today: {updates['completed_today']}")
        print(f"   Failed Deliveries: {updates['failed_deliveries']}")
        print(f"   Weather: {updates['weather']}")
        print(f"   Traffic: {updates['traffic']}")
        print(f"   Fuel Price: ${updates['fuel_price']}")
        print(f"   System Status: {updates['system_status']}")
        
        if i < 2:  # Don't sleep after the last update
            import time
            time.sleep(1)

def main():
    """Main demo function"""
    print("🚀 AI-Driven Logistics Optimization Dashboard Demo")
    print("=" * 60)
    print("This demo showcases the key features and capabilities of the dashboard.")
    print()
    
    try:
        # Demo data generation
        delivery_data, feedback_data, route_data, kpi_metrics = demo_data_generation()
        
        # Demo machine learning
        predictor = demo_machine_learning()
        
        # Demo route optimization
        optimizer = demo_route_optimization()
        
        # Demo predictive analytics
        demo_predictive_analytics()
        
        # Demo real-time updates
        demo_real_time_updates()
        
        print("\n🎉 Demo completed successfully!")
        print("\n📋 Dashboard Features Demonstrated:")
        print("   ✅ Real-time data generation")
        print("   ✅ KPI calculation and monitoring")
        print("   ✅ Machine learning model training")
        print("   ✅ Route optimization algorithms")
        print("   ✅ Predictive analytics")
        print("   ✅ Real-time updates simulation")
        
        print("\n🚀 To run the full dashboard:")
        print("   python app.py")
        print("   Then open: http://localhost:8050")
        
    except Exception as e:
        print(f"\n❌ Demo failed: {e}")
        print("Please check your installation and try again.")

if __name__ == "__main__":
    main()
