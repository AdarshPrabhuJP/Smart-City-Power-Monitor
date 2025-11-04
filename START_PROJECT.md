# 🏙️ Smart City Power Monitor - Quick Start Guide

## 📁 Project Structure (Essential Files Only)

```
smartcity_power_monitor/
├── docker-compose.yml          # Docker services configuration
├── prometheus.yml              # Prometheus configuration  
├── logstash.conf              # Logstash pipeline
├── api_power_monitor.py       # Power grid metrics for Prometheus (city power, outages)
├── smart_realistic_feeder.py  # Enhanced data generator (REAL WEATHER DATA for Kibana)
├── requirements.txt           # Python dependencies
├── README.md                  # Project documentation
├── START_PROJECT.md          # This quick start guide
├── dashboards/
│   └── smartcity_dashboard.ndjson  # Kibana dashboard import
└── unused/                    # Old/test files (not needed)
```

## 🚀 Quick Start (3 Steps)

### Step 1: Start Infrastructure
```bash
cd smartcity_power_monitor
docker-compose up -d
```

### Step 2: Start Data Collection
**For Kibana Dashboard (Recommended):**
```bash
python smart_realistic_feeder.py
```

**For Prometheus Metrics (Alternative):**
```bash
python api_power_monitor.py
```

### Step 3: Open Dashboards
**Kibana Dashboard:**
- Kibana: http://localhost:5601
- Import dashboard: `dashboards/smartcity_dashboard.ndjson`
- View: Analytics → Dashboard → "Smart City Power Monitor"

**Prometheus Dashboard:**
- Prometheus: http://localhost:9090
- Metrics: http://localhost:8080/metrics
- Query examples: `api_up`, `api_latency_seconds`

## 🎯 What This System Does

**Smart City Power Monitor (Kibana - Enhanced):**
✅ **Real Weather Data**: Fetches live temperature from 8 Indian cities
✅ **Smart Calculations**: Converts weather to realistic power usage  
✅ **Professional Metrics**: Grid stability, outages, carbon footprint
✅ **Live Dashboard**: Real-time visualization in Kibana

**Power Grid Monitor (Prometheus - Basic):**
✅ **City Power Metrics**: Power usage, outages, grid stability
✅ **Simulated Data**: Generated power grid data
✅ **Prometheus Integration**: Metrics at /metrics endpoint
✅ **Time Series**: Historical power data tracking

## 📊 Key Features

- **8 Indian Cities**: Mumbai, Delhi, Bangalore, Chennai, Kolkata, Hyderabad, Pune, Ahmedabad
- **Real APIs**: OpenWeatherMap, Carbon Intensity API
- **Smart Correlations**: Hot weather = Higher AC usage = More power
- **Professional Output**: Looks like real grid monitoring system

## 🔧 Troubleshooting

**No data in dashboard?**
- Check if `smart_realistic_feeder.py` is running
- Set Kibana time range to "Last 24 hours"

**Docker issues?**
- Run: `docker-compose down` then `docker-compose up -d`

**Need old files?**
- Check the `unused/` folder

## 🎓 For Demonstration

**Show Professor:**

**Option 1 - Smart City Focus:**
1. Run `smart_realistic_feeder.py`
2. Show Kibana dashboard with weather-power correlations
3. Highlight real weather data integration

**Option 2 - Power Grid Focus:**
1. Run `api_power_monitor.py` 
2. Show Prometheus dashboard with power metrics
3. Demonstrate city power monitoring

**Option 3 - Full System:**
1. Run both scripts simultaneously
2. Show both Kibana and Prometheus dashboards
3. Complete monitoring ecosystem

**Key Points:**
- "Real-time API and infrastructure monitoring"
- "Integrated weather and power grid data"
- "Professional monitoring stack (ELK + Prometheus)"
- "Industry-standard metrics and dashboards"