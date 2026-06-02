# 🌾 Intelligent IoT Eco-Garden Automation Hub

![Cisco](https://img.shields.io/badge/Simulated%20In-Cisco%20Packet%20Tracer-blue?style=for-the-badge&logo=cisco&logoColor=white)
![Python](https://img.shields.io/badge/Language-Python%202.7-yellow?style=for-the-badge&logo=python&logoColor=white)

An end-to-end smart farming and precision agriculture ecosystem simulated within **Cisco Packet Tracer**. The project models an intelligent single-MCU edge controller handling environmental telemetry across distinct multi-crop layouts (Jasmine and Sunflower lines) to optimize water resources and automate asset protection.

---

## 🛠️ System Architecture & Pin Mapping

The entire network runs efficiently on **one single MCU-PT micro-controller board**, eliminating unnecessary hardware overhead and complex dual-board routing:

### 🔹 Actuators (Digital Execution Outputs)
* **MCU Pin D0:** `Sprinkler_Jasmine` (Automated Morning Shift Line)
* **MCU Pin D1:** `Sprinkler_Sunflower` (Automated Evening Shift Line)

### 🔹 Sensing Grid (Data Inputs)
* **MCU Pin A0:** Ambient Temperature Sensor ($\degree$C Monitoring)
* **MCU Pin A1:** Ambient Humidity Sensor (Air Moisture %)
* **MCU Pin A2:** Tank Level Safety Sensor (Submerged Workaround Configuration)
* **MCU Pin A3:** Barometric Pressure Simulation Dial (Potentiometer)
* **MCU Pin D2:** Soil Moisture Grid (Ground Saturation Monitoring)

---

## 🧠 Embedded Automation & Business Logic

Rather than operating on basic, static electrical timers, the system runs a local Python edge script that dynamically evaluates environmental variables using four main programmatic rules:

1. **🔒 Tank Safety Cutoff (Hardware Protection):** Instantly terminates irrigation sequences if the storage reservoir drops below safe thresholds. This keeps the pump offline when dry to protect the physical motor from burning out.
2. **🌧️ Predictive Barometric Forecasting:** Evaluates atmospheric drops in air pressure paired with high humidity values to anticipate incoming rainstorms. The system proactively skips upcoming watering shifts, conserving tank water and letting nature handle irrigation for free.
3. **🌱 Saturated Soil Skip:** Checks the ground moisture grid before opening valves. If the soil is already saturated from past cycles, it skips watering to prevent root-drowning and waterlogging.
4. **🔥 Dynamic Climate Tuning:** Automatically scales sprinkler execution run-times based on temperature thresholds. It boosts watering time (+2s) during intense heatwaves to counter rapid evaporation, and scales down run-time (-2s) in cold conditions.

---

## 💻 How to Run the Simulation

1. Clone this repository or download the `Smartfarming.pkt` file.
2. Open the file using **Cisco Packet Tracer**.
3. Click on the central **Smart_Garden_Hub** MCU board.
4. Open the **Programming** tab at the top and select `main.py`.
5. Click the green **Run** button to initialize the live terminal diagnostics window.
6. *Demo Tip:* Hold `Alt + Click` on the sensors or the potentiometer dial during execution to manipulate environment data and watch the algorithm adapt its watering choices live!
