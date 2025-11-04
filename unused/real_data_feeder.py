#!/usr/bin/env python3
import time
import requests
import json
from datetime import datetime

# Elasticsearch endpoint
ES_URL = "http://localhost:9200"
INDEX_NAME = "smartcity_power_metrics"

def send_to_elasticsearch(data):
    """Send data to Elasticsearch"""
    try:
        url = f"{ES_URL}/{INDEX_NAME}/_doc"
        headers = {'Content-Type': 'application/json'}
        response = requests.post(url, json=data, headers=headers)
        return response.status_code == 201
    except Exception as e:
        print(f"Error sending to Elasticsearch: {e}")
        return False

def get_carbon_intensity_data():
    """Get real carbon intensity data from National Grid ESO (UK)"""
    try:
        # Real-time carbon intensity API
        url = "https://api.carbonintensity.org.uk/intensity"
        response = requests.get(url, timeout=10)
        if response.status_code == 200:
            data = response.json()
            if data['data']:
                intensity = data['data'][0]['intensity']
                return {
                    'carbon_intensity': intensity['actual'] or intensity['forecast'],
                    'timestamp': data['data'][0]['from']
                }
    except Exception as e:
        print(f"Error fetching carbon data: {e}")
    return None

def get_electricity_maps_data():
    """Get real electricity data from ElectricityMaps API"""
    try:
        # Free tier - limited requests
        zones = ['IN-DL', 'IN-MH', 'IN-KA', 'IN-TN']  # Delhi, Maharashtra, Karnataka, Tamil Nadu
        results = []
        
        for zone in zones:
            url = f"https://api.electricitymap.org/v3/carbon-intensity/latest?zone={zone}"
            headers = {'auth-token': 'free-tier'}  # Free tier token
            
            response = requests.get(url, headers=headers, timeout=10)
            if response.status_code == 200:
                data = response.json()
                results.append({
                    'zone': zone,
                    'carbon_intensity': data.get('carbonIntensity', 0),
                    'datetime': data.get('datetime')
                })
        
        return results
    except Exception as e:
        print(f"Error fetching electricity maps data: {e}")
    return []

def get_openweather_energy_data():
    """Get weather data that affects energy consumption"""
    try:
        # Indian cities coordinates
        cities = {
            'Mumbai': {'lat': 19.0760, 'lon': 72.8777},
            'Delhi': {'lat': 28.7041, 'lon': 77.1025},
            'Bangalore': {'lat': 12.9716, 'lon': 77.5946},
            'Chennai': {'lat': 13.0827, 'lon': 80.2707}
        }
        
        results = []
        api_key = "dea769fd19014ce280b666fe2a0ff4b5"  # Your OpenWeatherMap API key
        
        for city, coords in cities.items():
            url = f"https://api.openweathermap.org/data/2.5/weather?lat={coords['lat']}&lon={coords['lon']}&appid={api_key}&units=metric"
            
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                data = response.json()
                # Convert weather to estimated power demand
                temp = data['main']['temp']
                humidity = data['main']['humidity']
                
                # Estimate power usage based on temperature (AC usage)
                base_power = 1000  # Base load
                temp_factor = max(0, (temp - 25) * 50)  # AC usage increases with temp > 25°C
                humidity_factor = humidity * 10  # Humidity affects comfort, more AC
                
                estimated_power = base_power + temp_factor + humidity_factor
                
                results.append({
                    'city': city,
                    'temperature': temp,
                    'humidity': humidity,
                    'estimated_power_kw': estimated_power,
                    'weather': data['weather'][0]['description']
                })
        
        return results
    except Exception as e:
        print(f"Error fetching weather data: {e}")
    return []

def get_real_time_data():
    """Fetch all available real-time data"""
    timestamp = datetime.now().isoformat()
    
    # Get carbon intensity data
    carbon_data = get_carbon_intensity_data()
    if carbon_data:
        doc = {
            "@timestamp": timestamp,
            "metric_name": "carbon_intensity_gco2_kwh",
            "value": carbon_data['carbon_intensity'],
            "city": "UK_Grid",
            "data_source": "National_Grid_ESO"
        }
        send_to_elasticsearch(doc)
        print(f"✓ Real carbon intensity: {carbon_data['carbon_intensity']} gCO2/kWh")
    
    # Get electricity maps data
    elec_data = get_electricity_maps_data()
    for item in elec_data:
        doc = {
            "@timestamp": timestamp,
            "metric_name": "regional_carbon_intensity",
            "value": item['carbon_intensity'],
            "city": item['zone'],
            "data_source": "ElectricityMaps"
        }
        send_to_elasticsearch(doc)
        print(f"✓ Real regional data {item['zone']}: {item['carbon_intensity']} gCO2/kWh")
    
    # Get weather-based power estimates
    weather_data = get_openweather_energy_data()
    for item in weather_data:
        # Send temperature data
        doc = {
            "@timestamp": timestamp,
            "metric_name": "temperature_celsius",
            "value": item['temperature'],
            "city": item['city'],
            "data_source": "OpenWeatherMap"
        }
        send_to_elasticsearch(doc)
        
        # Send estimated power based on weather
        doc = {
            "@timestamp": timestamp,
            "metric_name": "weather_based_power_kw",
            "value": item['estimated_power_kw'],
            "city": item['city'],
            "data_source": "Weather_Estimated"
        }
        send_to_elasticsearch(doc)
        print(f"✓ {item['city']} temp: {item['temperature']}°C, estimated power: {item['estimated_power_kw']:.0f}kW")

def main():
    print("🌍 Starting REAL-TIME energy data collection...")
    print("Data sources:")
    print("- UK Carbon Intensity (National Grid ESO)")
    print("- Regional Carbon Data (ElectricityMaps)")
    print("- Weather-based Power Estimates (OpenWeatherMap)")
    print()
    
    while True:
        try:
            print(f"--- Fetching real data at {datetime.now().strftime('%H:%M:%S')} ---")
            get_real_time_data()
            print()
            time.sleep(30)  # Fetch every 30 seconds to respect API limits
        except KeyboardInterrupt:
            print("Shutting down...")
            break
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(30)

if __name__ == '__main__':
    main()