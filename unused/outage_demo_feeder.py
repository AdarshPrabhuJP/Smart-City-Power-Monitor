#!/usr/bin/env python3
import requests
import json
import time
from datetime import datetime, timezone
import random

ES_URL = "http://localhost:9200"
INDEX_NAME = "smartcity_power_metrics"

def send_data(data):
    try:
        url = f"{ES_URL}/{INDEX_NAME}/_doc"
        response = requests.post(url, json=data, headers={'Content-Type': 'application/json'})
        return response.status_code == 201
    except Exception as e:
        print(f"Error: {e}")
        return False

def generate_demo_outages():
    cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune', 'Ahmedabad']
    
    while True:
        timestamp = datetime.now(timezone.utc).isoformat()
        
        print(f"--- Generating outage demo data at {datetime.now().strftime('%H:%M:%S')} ---")
        
        for city in cities:
            # Create more realistic outage scenarios for demo
            outage_scenarios = [
                0,  # No outage (40% chance)
                random.uniform(2, 8),    # Minor outage (25% chance)
                random.uniform(10, 25),  # Medium outage (20% chance)
                random.uniform(30, 60),  # Major outage (10% chance)
                random.uniform(60, 120)  # Critical outage (5% chance)
            ]
            
            weights = [40, 25, 20, 10, 5]
            outage_duration = random.choices(outage_scenarios, weights=weights)[0]
            
            # Recovery time based on outage duration
            if outage_duration == 0:
                recovery_time = 0
                stability = random.uniform(90, 98)
            elif outage_duration < 10:
                recovery_time = random.uniform(1, 5)
                stability = random.uniform(80, 90)
            elif outage_duration < 30:
                recovery_time = random.uniform(5, 15)
                stability = random.uniform(60, 80)
            else:
                recovery_time = random.uniform(15, 45)
                stability = random.uniform(30, 60)
            
            # Power usage affected by outages
            base_power = random.uniform(1500, 4000)
            if outage_duration > 0:
                power_usage = base_power * random.uniform(0.3, 0.7)  # Reduced during outage
            else:
                power_usage = base_power
            
            # Temperature (realistic)
            temperature = random.uniform(25, 38)
            
            # Send all metrics
            metrics = [
                {
                    "@timestamp": timestamp,
                    "city": city,
                    "metric_name": "city_outage_duration_min",
                    "value": round(outage_duration, 1),
                    "data_source": "Grid_Monitor"
                },
                {
                    "@timestamp": timestamp,
                    "city": city,
                    "metric_name": "city_recovery_time_min",
                    "value": round(recovery_time, 1),
                    "data_source": "Grid_Monitor"
                },
                {
                    "@timestamp": timestamp,
                    "city": city,
                    "metric_name": "grid_stability_score",
                    "value": round(stability, 1),
                    "data_source": "Grid_Monitor"
                },
                {
                    "@timestamp": timestamp,
                    "city": city,
                    "metric_name": "city_power_usage_kw",
                    "value": round(power_usage, 2),
                    "data_source": "Smart_Grid"
                },
                {
                    "@timestamp": timestamp,
                    "city": city,
                    "metric_name": "temperature_celsius",
                    "value": round(temperature, 1),
                    "data_source": "Weather_Station"
                }
            ]
            
            for metric in metrics:
                send_data(metric)
            
            # Print outage info for cities with outages
            if outage_duration > 0:
                print(f"⚠️  {city}: Outage {outage_duration:.1f}min, Recovery {recovery_time:.1f}min, Stability {stability:.1f}%")
            else:
                print(f"✅ {city}: No outage, Stability {stability:.1f}%")
        
        print(f"--- Batch completed ---")
        time.sleep(20)

if __name__ == '__main__':
    print("🚨 Starting outage demonstration feeder...")
    print("📊 Generating realistic outage scenarios for visualization")
    print("⚡ More frequent outages for demo purposes")
    print("=" * 60)
    
    try:
        generate_demo_outages()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down outage demo feeder...")