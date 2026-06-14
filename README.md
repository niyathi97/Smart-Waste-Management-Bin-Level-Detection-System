# 🗑 Smart Waste Management & Bin Level Detection System

## 📌 Overview

The Smart Waste Management & Bin Level Detection System is an IoT-based project that monitors garbage bin fill levels in real time. It simulates ultrasonic sensor readings, calculates fill percentages, generates alerts when bins become full, stores logs, and visualizes data through an interactive dashboard.

This project is implemented using Python simulation and does not require actual IoT hardware or datasets.

---

## 🎯 Problem Statement

Traditional waste collection follows fixed schedules, which can lead to:

- Overflowing bins
- Unnecessary collection trips
- Increased operational costs
- Poor environmental hygiene

This project solves these problems using IoT-based monitoring and alert systems.

---

## 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- Matplotlib
- NumPy
- Git & GitHub

---

## 📡 IoT Concepts Used

- Sensor Simulation
- Real-Time Monitoring
- Fill Percentage Calculation
- Alert Generation
- Dashboard Visualization
- Data Logging

---

## 📂 Project Structure

```text
Smart_Waste_Management_Bin_Level_Detection_System
│
├── code
│      waste_monitor.py
│
├── data
│      bin_logs.csv
│
├── ui
│
├── main.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## ✨ Features

✅ Ultrasonic Sensor Simulation

✅ Bin Fill Percentage Calculation

✅ Empty / Half Full / Full Detection

✅ Full Bin Alerts

✅ CSV Logging

✅ Interactive Dashboard

---

## 🔄 Workflow

```text
Ultrasonic Sensor
        ↓
Distance Measurement
        ↓
Fill Percentage Calculation
        ↓
Threshold Check
        ↓
Alert Generation
        ↓
CSV Logging
        ↓
Dashboard Visualization
```

---

## 📏 Formula Used

```text
Fill Percentage = ((Bin Height - Distance) / Bin Height) × 100
```

---

## 🚦 Bin Status Classification

| Fill Percentage | Status |
|----------------|--------|
| 0–30% | Empty 🟢 |
| 31–79% | Half Full 🟡 |
| 80–100% | Full 🔴 |

---

## 🚀 Installation

```bash
git clone https://github.com/YOUR_USERNAME/Smart-Waste-Management-Bin-Level-Detection-System.git

cd Smart-Waste-Management-Bin-Level-Detection-System

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

---

## ▶ Run the Project

### Run Waste Simulation

```bash
cd code
python waste_monitor.py
```

### Run Dashboard

Open another terminal:

```bash
streamlit run main.py
```

Dashboard URL:

```text
http://localhost:8501
```

---

## 📊 Sample Output

```text
===== Smart Waste Monitoring System =====

Distance        : 6 cm
Fill Percentage : 80.0 %
Bin Status      : Full 🔴
Alert           : Collect Waste
```

---

## 📁 Data Logging

Logs are automatically stored in:

```text
data/bin_logs.csv
```

No external dataset is required.

---

## 📷 Screenshots to Add

Store screenshots in the `ui/` folder:

- Project Folder Structure
- Dashboard Screenshot
- Fill Percentage Graph
- Distance Graph
- Full Bin Alert
- CSV File Screenshot
- GitHub Repository Screenshot

---

## 🌍 Real-World Applications

- Smart Cities
- Municipal Corporations
- Airports
- Railway Stations
- Shopping Malls
- Smart Campuses
- Waste Collection Companies

---

## 🔮 Future Improvements

- ESP32 Integration
- MQTT Support
- GPS Tracking
- Route Optimization
- Mobile App Alerts
- AI-Based Waste Prediction
- Multiple Bin Monitoring

---

## 📚 Learning Outcomes

Through this project, I learned:

- IoT Concepts
- Sensor Integration
- Dashboard Development
- Data Logging
- Git & GitHub

---

## 👨‍💻 Author

**Neethu**

IoT | Python | Smart Waste Management | Automation

---

⭐ If you like this project, give it a star!
