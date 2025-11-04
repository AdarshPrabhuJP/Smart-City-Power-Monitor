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

def generate_consistent_data():
    cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune', 'Ahmedabad']
    
    while True:
        # Use UTC timestamp for consistency
        timestamp = datetime.now(timezone.utc).isoformat()
        batch_data = []
        
        print(f"--- Generating data batch at {datetime.now().strftime('%H:%M:%S')} ---")
        
        # Generate data for ALL cities in the same timestamp
        for city in cities:
            # Base values with realistic patterns
            hour = datetime.now().hour
            
            # Temperature (realistic for Indian cities)
            if city in ['Mumbai', 'Chennai']:  # Coastal cities
                base_temp = random.uniform(28, 35)
            elif city in ['Delhi', 'Kolkata']:  # Northern cities
                base_temp = random.uniform(25, 40)
            else:  # Other cities
                base_temp = random.uniform(22, 38)
            
            # Power usage based on temperature and time
            base_power = 1500  # Base load
            temp_factor = max(0, (base_temp - 25) * 80)  # AC usage
            time_factor = 1.5 if 9 <= hour <= 21 else 0.7  # Day/night
            power_usage = (base_power + temp_factor) * time_factor + random.uniform(-200, 200)
            
            # Outage simulation (mostly no outages)
            outage_chance = random.random()
            if outage_chance < 0.05:  # 5% chance of outage
                outage_duration = random.uniform(5, 45)
                recovery_time = random.uniform(2, 15)
                stability = random.uniform(30, 60)
            else:
                outage_duration = 0
                recovery_time = 0
                stability = random.uniform(85, 98)
            
            # Create all metrics for this city with same timestamp
            metrics = [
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
                    "value": round(base_temp, 1),
                    "data_source": "Weather_Station"
                },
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
                }
            ]
            
            batch_data.extend(metrics)
        
        # Send all data in batch
        success_count = 0
        for data in batch_data:
            if send_data(data):
                success_count += 1
        
        print(f"✓ Successfully sent {success_count}/{len(batch_data)} records")
        print(f"✓ Data for {len(cities)} cities at {timestamp}")
        
        # Wait 15 seconds before next batch
        time.sleep(15)

if __name__ == '__main__':
    print("🚀 Starting consistent data feeder...")
    print("📊 Generating data for 8 Indian cities every 15 seconds")
    print("🕐 Using UTC timestamps for consistency")
    print("=" * 60)
    
    try:
        generate_consistent_data()
    except KeyboardInterrupt:
        print("\n🛑 Shutting down data feeder...")