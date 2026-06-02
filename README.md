![Cisco](https://img.shields.io/badge/Simulated%20In-Cisco%20Packet%20Tracer-blue?style=for-the-badge&logo=cisco&logoColor=white)

# Smart IoT Eco-Garden Automation Hub

An intelligent, single-MCU smart farming simulation designed in Cisco Packet Tracer. The system utilizes predictive weather algorithms and physical sensory feedback to optimize water consumption for multi-crop environments.

## 🚀 System Architecture & Pin Mapping
* **MCU Pin D0:** Jasmine Sprinkler Line (Morning Shift)
* **MCU Pin D1:** Sunflower Sprinkler Line (Evening Shift)
* **MCU Pin A0:** Ambient Temperature Sensor
* **MCU Pin A1:** Ambient Humidity Sensor
* **MCU Pin A2:** Tank Level Safety Sensor (Workaround Configuration)
* **MCU Pin A3:** Barometric Pressure Prediction Dial (Potentiometer)
* **MCU Pin D2:** Soil Moisture Grid

## 🧠 Embedded Automation Rules
1. **Tank Safety Cutoff:** Instantly terminates irrigation if the reservoir drops below safe thresholds to protect pump hardware.
2. **Predictive Rain Forecasting:** Combines dropping barometric pressure and climbing humidity variables to pre-emptively skip watering cycles before active rainfall begins.
3. **Dynamic Climate Tuning:** Automatically extends sprinkler run-time (+2s) during high heat waves to counter evaporation, and minimizes run-time (-2s) in cold climates.
