# Smart-AI-Water-Monitoring-System
AI-powered real-time water quality monitoring system using ESP32, FastAPI, and Machine Learning with live dashboard, WebSocket updates, risk scoring (0–100), SMS alerts, and disease prediction for preventive healthcare.
Overview

This project is an AI-powered IoT solution designed to monitor water quality in real time and prevent waterborne diseases through intelligent risk prediction and automated alert systems.

The system integrates ESP32-based sensors with a FastAPI backend and a live WebSocket dashboard to provide continuous monitoring, AI-based risk scoring, and instant SMS notifications when contamination is detected.

Problem Statement

Unsafe water is one of the leading causes of preventable diseases such as cholera, typhoid, and gastrointestinal infections. Most water monitoring systems are reactive rather than preventive.

This project focuses on early contamination detection and preventive healthcare through intelligent automation.

Key Features

• Real-time sensor monitoring (TDS, Turbidity, Temperature)
• pH estimation using correlation model
• AI-based risk score prediction (0–100)
• Machine Learning regression model for severity estimation
• Automated SMS alerts for UNSAFE and CRITICAL levels
• Live WebSocket dashboard (no refresh required)
• Circular animated risk gauge
• Risk heatmap visualization
• Moving average analytics
• Historical data export (CSV)
• Premium glassmorphism UI
• Mobile responsive design

System Architecture

ESP32 → WiFi → FastAPI Backend →
AI Risk Engine → Database Storage →
WebSocket Push → Live Dashboard
If Risk ≥ Threshold → SMS Alert

AI Intelligence

The system combines:

Rule-based threshold classification

Regression-based ML risk prediction

Trend detection for increasing contamination

Risk levels:
SAFE → WARNING → UNSAFE → CRITICAL

The AI also maps contamination parameters to possible health impacts and provides preventive recommendations.

Technology Stack

Frontend:
• HTML5
• CSS3 (Glassmorphism + Neon UI)
• JavaScript
• Chart.js
• WebSockets

Backend:
• FastAPI
• SQLAlchemy
• SQLite / PostgreSQL
• Scikit-learn
• Twilio SMS API

Hardware:
• ESP32
• TDS Sensor
• Turbidity Sensor
• DS18B20 Temperature Sensor

Real-World Applications

• Rural water safety monitoring
• Smart city infrastructure
• Apartment water management
• Hospital and laboratory monitoring
• Community water tank systems

Future Scope

• Direct pH sensor integration
• Cloud deployment (AWS / Azure)
• Mobile app integration
• Multi-device monitoring
• Predictive contamination forecasting
