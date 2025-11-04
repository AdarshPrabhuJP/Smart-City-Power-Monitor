<<<<<<< HEAD
# Smart City Power Usage & Outage Monitor

A comprehensive monitoring system for smart city power infrastructure using Prometheus, ELK Stack, and Docker.

## 🏗️ Architecture

- **Prometheus**: Metrics collection and storage
- **Elasticsearch**: Data indexing and search
- **Logstash**: Data processing pipeline
- **Kibana**: Visualization and dashboards
- **Python API**: Simulated power data generation

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- Python 3.7+ (for running the data generator)

### Setup Steps

1. **Start the monitoring stack:**
   ```bash
   docker-compose up -d
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the power data generator:**
   ```bash
   python api_power_monitor.py
   ```

4. **Access the services:**
   - Prometheus: http://localhost:9090
   - API Metrics: http://localhost:8000/metrics
   - Elasticsearch: http://localhost:9200
   - Kibana: http://localhost:5601

## 📊 Metrics Generated

The system monitors the following metrics for 8 major Indian cities:

- `city_power_usage_kw`: Real-time power consumption in kilowatts
- `city_outage_duration_min`: Current outage duration in minutes
- `city_recovery_time_min`: Time taken to recover from outages
- `grid_stability_score`: Grid stability score (0-100)

## 🎯 Dashboard Features

The Kibana dashboard includes:

- **Line Chart**: Power usage trends over time per city
- **Bar Chart**: Outage duration comparison across cities
- **Pie Chart**: Grid stability distribution
- **Heatmap**: Power demand intensity by city and time
- **Table**: Top cities by power metrics

## 🔧 Configuration

### Prometheus Configuration
- Scrapes metrics every 15 seconds from the Python API
- Stores time-series data for analysis

### Logstash Pipeline
- Polls Prometheus for metrics data
- Transforms and forwards to Elasticsearch
- Creates daily indices: `smartcity_power_metrics-YYYY.MM.dd`

### Data Simulation
- Simulates realistic power usage patterns
- Higher consumption during day hours (6 AM - 10 PM)
- Random outage events with recovery times
- Grid stability scores based on outage status

## 🛠️ Troubleshooting

1. **Services not starting**: Check Docker logs with `docker-compose logs [service-name]`
2. **No metrics in Kibana**: Ensure the Python script is running and Prometheus is scraping
3. **Connection issues**: Verify all services are on the same Docker network

## 📈 Expected Outputs

- Real-time power consumption visualization
- Outage pattern analysis
- Grid stability monitoring
- Historical trend analysis
- Automated dashboard refresh every 5 seconds

## 🎛️ Monitoring URLs

- **Prometheus Targets**: http://localhost:9090/targets
- **Prometheus Metrics**: http://localhost:9090/graph
- **Raw API Metrics**: http://localhost:8000/metrics
- **Elasticsearch Health**: http://localhost:9200/_cluster/health
- **Kibana Dashboard**: http://localhost:5601/app/dashboards

## 🔄 Data Flow

1. Python script generates simulated power metrics
2. Prometheus scrapes metrics every 15 seconds
3. Logstash polls Prometheus and forwards to Elasticsearch
4. Kibana visualizes data with auto-refresh
5. Dashboard updates in real-time

## 🛑 Shutdown

To stop all services:
```bash
docker-compose down
```

To stop the Python data generator, press `Ctrl+C` in the terminal.
=======
# Smart-City-Power-Monitor
Real-time Smart City Power Usage &amp; Outage Monitor using Prometheus, ELK Stack, and Docker
>>>>>>> 2e69e9c8485a12be29cffa5977fe996db198e41e
