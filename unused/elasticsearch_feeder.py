#!/usr/bin/env python3
import time
import random
import requests
import json
from datetime import datetime

# Elasticsearch endpoint
ES_URL = "http://localhost:9200"
INDEX_NAME = "smartcity_power_metrics"

# Indian cities
CITIES = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune', 'Ahmedabad']

def send_to_elasticsearch(data):
    """Send data directly to Elasticsearch"""
    try:
        url = f"{ES_URL}/{INDEX_NAME}/_doc"
        headers = {'Content-Type': 'application/json'}
        response = requests.post(url, json=data, headers=headers)
        return response.status_code == 201
    except Exception as e:
        print(f"Error sending to Elasticsearch: {e}")
        return False

def generate_power_data():
    """Generate and send power data to Elasticsearch"""
    while True:
        timestamp = datetime.now().isoformat()
        
        for city in CITIES:
            # Power usage data
            hour = datetime.now().hour
            base_usage = random.uniform(500, 5000)
            usage = base_usage * (1.5 if 6 <= hour <= 22 else 0.8)
            
            # Outage data
            outage = random.choices([0, random.uniform(1, 60)], weights=[85, 15])[0]
            recovery = random.uniform(1, 30) if outage > 0 else 0
            stability = random.uniform(70, 100) if outage == 0 else random.uniform(30, 70)
            
            # Send each metric
            metrics = [
                {"metric_name": "city_power_usage_kw", "value": usage},
                {"metric_name": "city_outage_duration_min", "value": outage},
                {"metric_name": "city_recovery_time_min", "value": recovery},
                {"metric_name": "grid_stability_score", "value": stability}
            ]
            
            for metric in metrics:
                doc = {
                    "@timestamp": timestamp,
                    "city": city,
                    "metric_name": metric["metric_name"],
                    "value": metric["value"]
                }
                
                if send_to_elasticsearch(doc):
                    print(f"✓ Sent {metric['metric_name']} for {city}: {metric['value']:.2f}")
        
        print(f"--- Data batch sent at {timestamp} ---")
        time.sleep(15)

if __name__ == '__main__':
    print("Starting Elasticsearch data feeder...")
    print("Sending data to:", ES_URL)
    
    try:
        generate_power_data()
    except KeyboardInterrupt:
        print("Shutting down...")