#!/usr/bin/env python3
import time
import random
from prometheus_client import start_http_server, Gauge, Counter
import threading

# Metrics
city_power_usage = Gauge('city_power_usage_kw', 'Power usage in kilowatts', ['city'])
city_outage_duration = Gauge('city_outage_duration_min', 'Outage duration in minutes', ['city'])
city_recovery_time = Gauge('city_recovery_time_min', 'Recovery time in minutes', ['city'])
grid_stability_score = Gauge('grid_stability_score', 'Grid stability score (0-100)', ['city'])

# Indian cities for simulation
CITIES = ['Mumbai', 'Delhi', 'Bangalore', 'Chennai', 'Kolkata', 'Hyderabad', 'Pune', 'Ahmedabad']

def simulate_power_data():
    """Simulate power data for Indian cities"""
    while True:
        for city in CITIES:
            # Simulate power usage (500-5000 kW)
            base_usage = random.uniform(500, 5000)
            # Add time-based variation (higher during day)
            hour = time.localtime().tm_hour
            if 6 <= hour <= 22:  # Day time
                usage = base_usage * random.uniform(1.2, 1.8)
            else:  # Night time
                usage = base_usage * random.uniform(0.6, 1.0)
            
            city_power_usage.labels(city=city).set(usage)
            
            # Simulate outages (0-60 minutes, mostly 0)
            outage = random.choices([0, random.uniform(1, 60)], weights=[85, 15])[0]
            city_outage_duration.labels(city=city).set(outage)
            
            # Recovery time (1-30 minutes if there's an outage)
            recovery = random.uniform(1, 30) if outage > 0 else 0
            city_recovery_time.labels(city=city).set(recovery)
            
            # Grid stability (70-100, lower if outage)
            stability = random.uniform(70, 100) if outage == 0 else random.uniform(30, 70)
            grid_stability_score.labels(city=city).set(stability)
        
        time.sleep(15)

if __name__ == '__main__':
    # Start metrics server
    start_http_server(8000)
    print("Metrics server started on port 8000")
    print("Visit http://localhost:8000/metrics to see metrics")
    
    # Start data simulation in background
    data_thread = threading.Thread(target=simulate_power_data, daemon=True)
    data_thread.start()
    
    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Shutting down...")