#code inside the MCU
from gpio import *
from time import *

# 1. PIN ASSIGNMENTS (Matching your physical custom cables)
JASMINE_SPRINKLER   = 0  # Connected to Physical Pin D0
SUNFLOWER_SPRINKLER = 1  # Connected to Physical Pin D1

TEMP_PIN      = 6  # Connected to Physical Pin A0
HUMID_PIN     = 7  # Connected to Physical Pin A1
TANK_PIN      = 8  # Connected to Physical Pin A2 (Your Workaround Tank Sensor)
PRESSURE_PIN  = 9  # Connected to Physical Pin A3 (Potentiometer)
SOIL_PIN      = 2  # Connected to Physical Pin D2 (Soil Moisture Sensor)

def evaluate_environment():
    # 2. READ ELECTRICAL VALUES FROM SENSORS
    temp = analogRead(TEMP_PIN)
    humidity = analogRead(HUMID_PIN)
    tank_wetness = analogRead(TANK_PIN)      # 0 = Dry/Empty, High = Wet/Full
    pressure = analogRead(PRESSURE_PIN)
    soil_moist = analogRead(SOIL_PIN)
    
    # Print status report to the bottom console screen
    print("\n--- Telemetry Diagnostic Scan ---")
    print("Soil Moisture: " + str(soil_moist) + " | Tank Sensor State: " + str(tank_wetness))
    print("Temp: " + str(temp) + "C | Humidity: " + str(humidity) + "% | Pressure: " + str(pressure) + "hPa")

    # 3. APPLY IRRIGATION DECISION RULES
    
    # RULE A: Safety Cutoff (If tank detector goes dry)
    if tank_wetness < 50:
        print("❌ CRITICAL ALERT: Water tank empty! Keeping pumps offline.")
        return "ABORT"

    # RULE B: Soil Saturated Check
    if soil_moist > 600:
        print("🌱 INFO: Soil is already wet enough. Skipping switch cycle.")
        return "SKIP"

    # RULE C: Barometric Rain Prediction
    if pressure < 300 and humidity > 700:
        print("🌧️ PREDICTION: Low pressure & high humidity. Rain expected! Skipping cycle.")
        return "SKIP"

    # RULE D: Dynamic Temperature Run-Times
    if temp > 40:
        print("🔥 CLIMATE: High Heat! Extending run-time to 5s to combat evaporation.")
        return 5  # Returns 5 seconds of watering time
    elif temp < 15:
        print("❄️ CLIMATE: Cold weather. Dropping run-time to 1s to prevent waterlogging.")
        return 1  # Returns 1 second of watering time
    else:
        print("☀️ CLIMATE: Optimal standard conditions. Routine 3s cycle active.")
        return 3  # Returns standard 3 seconds of watering time

def run_irrigation(sprinkler_pin, plant_name, run_time):
    # 4. EXECUTE HARDWARE ACTIONS
    print("🚀 [ACTION] Opening valve line for " + plant_name + ".")
    digitalWrite(sprinkler_pin, HIGH) # Sends 5V to the sprinkler (Turns it ON)
    sleep(run_time)
    print("🛑 [ACTION] Shutting down valve line for " + plant_name + ".")
    digitalWrite(sprinkler_pin, LOW)  # Drops voltage to 0V (Turns it OFF)

def main():
    # Set the sprinkler pins as Outputs so they can send electrical signals
    pinMode(JASMINE_SPRINKLER, OUTPUT)
    pinMode(SUNFLOWER_SPRINKLER, OUTPUT)
    
    # Initialize both sprinklers to be completely OFF at bootup
    digitalWrite(JASMINE_SPRINKLER, LOW)
    digitalWrite(SUNFLOWER_SPRINKLER, LOW)

    print("====================================================")
    print("         INTELLIGENT ECO-GARDEN SYSTEM ONLINE       ")
    print("====================================================")

    while True:
        # MORNING SHIFT LOGIC (JASMINE)
        print("\n=== SCHEDULE CYCLE: MORNING SHIFT (JASMINE) ===")
        decision = evaluate_environment()
        if type(decision) == int: # If the environment parameters cleared, it returns an integer number
            run_irrigation(JASMINE_SPRINKLER, "Jasmine Grid", decision)
        
        sleep(4) # Brief pause before shifting to the next scheduling block

        # EVENING SHIFT LOGIC (SUNFLOWER)
        print("\n=== SCHEDULE CYCLE: EVENING SHIFT (SUNFLOWER) ===")
        decision = evaluate_environment()
        if type(decision) == int:
            run_irrigation(SUNFLOWER_SPRINKLER, "Sunflower Grid", decision)
            
        print("\n=== LOG: TRANSITIONING TO OVERNIGHT STANDBY MONITORING ===")
        sleep(8) # Pause before starting the next day's morning cycle loop

if __name__ == "__main__":
    main()
