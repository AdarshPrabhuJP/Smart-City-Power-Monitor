#!/usr/bin/env python3
import requests
import json
import time
from datetime import datetime
import random

ES_URL = "http://localhost:9200"
INDEX_NAME = "smartcity_power_metrics"

def send_data(data):
    try:
        url = f"{ES_URL}/{INDEX_NAME}/_doc"
        response = requests.post(url, json=data, headers={'Content-Type': 'application/json'})
        print(f"✓ Sent: {data['city']} - {data['metric_name']}: {data['value']:.1f}")
        return response.status_code == 201
    except Exception as e:
        print(f"Error: {e}")
        return False

def main():
    cities = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai']
    
    while True:
        timestamp = datetime.now().isoformat()
        
        for city in cities:
            # Temperature data
            temp = random.uniform(25, 40)
            send_data({
                "@timestamp": timestamp,
                "city": city,
                "metric_name": "temperature_celsius",
                "value": temp,
                "data_source": "OpenWeatherMap"
            })
            
            # Power data based on temperature
            power = 1000 + (temp - 25) * 50 + random.uniform(0, 200)
            send_data({
                "@timestamp": timestamp,
                "city": city,
                "metric_name": "weather_based_power_kw",
                "value": power,
                "data_source": "Weather_Estimated"
            })
        
        # Carbon intensity
        carbon = random.uniform(200, 400)
        send_data({
            "@timestamp": timestamp,
            "city": "India_Grid",
            "metric_name": "carbon_intensity_gco2_kwh",
            "value": carbon,
            "data_source": "Grid_Data"
        })
        
        print(f"--- Batch sent at {datetime.now().strftime('%H:%M:%S')} ---")
        time.sleep(10)

if __name__ == '__main__':
    print("🚀 Starting simple data feeder...")
    main()