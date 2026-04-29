# STSMIRS Project: IoT Hardware Handover Guide

Hello! Welcome to the hardware engineering phase of the STSMIRS (Smart Tourist Safety Monitoring & Incident Response System) project. 

This document is designed to give you (and your AI assistant) all the context needed to effectively write the sensor code and integrate it into our larger Python-based software architecture.

## 📌 1. Overarching Project Context 
We are building a real-time safety monitoring system. 
- **The Core AI (Currently running on PC):** Reads live camera streams to detect if a tourist falls, steps into a restricted zone, or gets into a fight, using deep learning.
- **Your Component (IoT Vibration Sensor):** You are building an external sensor module using an **MPU6050 accelerometer** to detect crowd density, vibration anomalies, and movement direction. This physical data feeds into the system to supplement what the camera sees.

---

## 🎯 2. Your Mission: The MPU6050 Vibration Sensor
Your objective is to program the microcontroller (Raspberry Pi or Arduino/ESP32) to read the MPU6050 sensor data via I2C, process it locally, and transmit the results wirelessly to the PC.

### Step 1: Signal Processing Pipeline
Instead of just sending raw (X,Y,Z) data, we need the microcontroller to perform lightweight edge processing:
1. **Low-Pass Filter:** Apply a filter to clean the raw MPU6050 accelerometer data.
2. **RMS Energy Calculation:** Calculate the Root Mean Square (RMS) energy over a rolling time window.
3. **Density Classification:** Based on the RMS energy, classify the vibration level into `Low`, `Medium`, or `High` density/anomaly levels.
4. **Direction Inference (Optional):** If using multiple sensors, compare RMS peak timing across adjacent sensors to infer movement direction (e.g., crowd surge direction).

### Step 2: Wi-Fi Transmission (The Bridge)
The STSMIRS core runs a local Python architecture. The easiest way to get your sensor data into our system is via **HTTP POST requests** or **MQTT**.
- Program the microcontroller to connect to the same Wi-Fi network (or mobile hotspot) as the computer.
- Format the processed sensor data as a simple JSON string.
- Have the microcontroller send this JSON to the PC's IP address.

*JSON Example Format (Targeting `http://<PC_IP>:5000/event-trigger`):*
```json
{
  "device_id": "MPU6050-SENSOR-01",
  "event_type": "Crowd_Surge",
  "confidence_level": "Medium",
  "rms_energy": 4.5,
  "vibration_density": "High",
  "timestamp": "2026-03-19T10:00:00Z"
}
```

---

## 🤖 3. Instructions for the AI Assistant
_Dear AI Assistant working with the IoT Team Member:_

1. **Write the Microcontroller Code:** Generate the complete C++ (`.ino`) or Python (`.py` for Raspberry Pi with `smbus2` library) code to read from the MPU6050 via I2C.
2. **Implement DSP:** Include the code for the low-pass filter and the rolling RMS energy calculation.
3. **Implement the Network Stack:** Include the standard network libraries (`WiFi.h`/`HTTPClient.h` for ESP/Arduino or `requests` for Pi). Ensure the code successfully POSTs the JSON payload to the target IP address.
4. **Provide a Receiver Script:** Write a tiny Python script (e.g., `mock_sensor_server.py` using Flask) that the IoT developer can run on their PC to verify that the PC is successfully receiving the sensor data over the network. Save this test script in `d:\fight-detection-ai\tools\`.
5. **Explain the wiring:** Provide a clear markdown pinout/wiring guide showing how to connect the MPU6050 (VCC, GND, SCL, SDA) to the chosen board via I2C.
