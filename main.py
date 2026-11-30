import numpy as np
import matplotlib.pyplot as plt
print("=" *60)

print("AIRCRAFT HYDRAULIC SYSTEM")
print("HEALTH MONITORING & FAULT DETECTION")

print("=" * 60)

print("Project: Aerospace Engineering")
print("Purpose: Monitor hydraulic system health")
print("Data: Simulated aircraft sensor readings")

print("=" * 60)


# Creating simulated aircraft sensor data

pressure = np.array([3000, 2950, 2800, 2200, 1800])

temperature = np.array([35, 38, 40, 45, 55])

fluid_level = np.array([95, 92, 90, 85, 75])

print("Hydraulic Pressure:", pressure)
print("Hydraulic Temperature:", temperature)
print("Hydraulic Fluid Level:", fluid_level)

#define normal operating limits
pressure_limit=2500
temperature_limit=90
fluid_level_limit=30

print("normal operating limits")
print("minimum pressure :",
pressure_limit, "PSI")
print("maximum temperature :",
temperature_limit, "℃")
print("minimum fluid level :",
fluid_level_limit, "%")

# fault detection
print("\nHydraulic pressure fault detection")

for value in pressure:
    if value < pressure_limit:
        print(value,"PSI - low pressure detected")

    else:
        print(value,"PSI - normal pressure")

print("\nHydraulic temperature fault detection")
for value in temperature:
    
    if value > temperature_limit:
        print(value,"℃ - high temperature detected")
    else:
        print(value,"℃ - normal temperature")    

print("\nHydraulic fluid fault detection")
for value in fluid_level:

    if value < fluid_level_limit:
        print(value,"% - Low fluid level detected")       
    else:
        print(value,"% - normal fluid level")      

# Step 5: Overall system health monitoring

pressure_fault = np.any(pressure < pressure_limit)

temperature_fault = np.any(temperature > temperature_limit)

fluid_level_fault = np.any(fluid_level < fluid_level_limit)        

if pressure_fault or temperature_fault or fluid_level_fault:

    print("\nWARNING: Hydraulic System Fault Detected")

else:

    print("\nAircraft Hydraulic System Healthy")

# hydraulic pressure graph
plt.figure()
plt.plot(pressure, marker="o", color="blue", linewidth=2)
plt.title("aircraft hydraulic pressure")
plt.xlabel("sensor reading")
plt.ylabel("pressure (bar)")
plt.grid(True)

plt.savefig("graphs/hydraulic_pressure.png")

plt.show()

# hydraulic temperature graph
plt.figure()
plt.plot(temperature, marker="o", color="orange", linewidth=2)
plt.title("aircraft hydraulic temperature")
plt.xlabel("sensor reading")
plt.ylabel("temperature(°C)")
plt.grid(True)

plt.savefig("graphs/hydraulic_temperature.png")

plt.show()

# hydraulic fluid level graph

plt.figure()
plt.plot(fluid_level, marker="o", color="green", linewidth=2)
plt.title("aircraft hydraulic fluid level")
plt.xlabel("sensor reading")
plt.ylabel("fluid level (%)")
plt.grid(True)

plt.savefig("graphs/hydraulic_fluid_level.png")

plt.show()

# individual hydraulic fault identification
if pressure_fault:
    print("\nWarning: low hydralic pressure detected")
if temperature_fault:
    print("\nWarning: high hydraulic temperature detected")
if fluid_level_fault:
    print("\nWarning: low hydraulic fluid level detected")

if not(pressure_fault or temperature_fault or fluid_level_fault):
    print("\nAircraft hydraulic system healthy")

# overall hydraulic system health report

print("\n--- FINAL SYSTEM REPORT ---")

if pressure_fault or temperature_fault or fluid_level_fault:
    print("System Status: FAULT DETECTED")
    print("Maintenance Required")

else:
    print("System Status: NORMAL")
    print("Hydraulic System is Healthy")

# sensor status summary

print("\n--- SENSOR STATUS SUMMARY ---")

if pressure_fault:
    print("Hydraulic Pressure: FAULT DETECTED")
else:
    print("Hydraulic Pressure: NORMAL")

if temperature_fault:
    print("Hydraulic Temperature: FAULT DETECTED")
else:
    print("Hydraulic Temperature: NORMAL")

if fluid_level_fault:
    print("Hydraulic Fluid Level: FAULT DETECTED")
else:
    print("Hydraulic Fluid Level: NORMAL")    

#  Maintenance recommendations

print("\n--- MAINTENANCE RECOMMENDATIONS ---")

if pressure_fault:
    print("Check hydraulic pressure and inspect for possible leakage.")

if temperature_fault:
    print("Inspect hydraulic cooling system and fluid condition.")

if fluid_level_fault:
    print("Check hydraulic fluid level and inspect for leakage.")

if not (pressure_fault or temperature_fault or fluid_level_fault):
    print("No maintenance action indicated by simulated sensor data.")

#  Calculate overall system health score

total_sensors = 3

fault_count = (
    int(pressure_fault)
    + int(temperature_fault)
    + int(fluid_level_fault)
)

healthy_sensors = total_sensors - fault_count

health_score = (healthy_sensors / total_sensors) * 100

print("\n--- HYDRAULIC SYSTEM HEALTH SCORE ---")

print("System Health:", health_score, "%")

if health_score == 100:
    print("System Condition: EXCELLENT")

elif health_score >= 66:
    print("System Condition: GOOD")

elif health_score >= 33:
    print("System Condition: POOR")

else:
    print("System Condition: CRITICAL")    

#  System health score graph

plt.figure()

plt.bar(["System Health"], [health_score])

plt.title("Aircraft Hydraulic System Health Score")
plt.ylabel("Health Score (%)")

plt.ylim(0, 100)

plt.grid(axis="y")

plt.show()    


# Step 9: Save hydraulic health report

system_status = "FAULT DETECTED" if (
    pressure_fault or temperature_fault or fluid_level_fault
) else "NORMAL"

report = f"""
================================
AIRCRAFT HYDRAULIC HEALTH REPORT
================================

System Status: {system_status}

Hydraulic Pressure:
{"FAULT DETECTED" if pressure_fault else "NORMAL"}

Hydraulic Temperature:
{"FAULT DETECTED" if temperature_fault else "NORMAL"}

Hydraulic Fluid Level:
{"FAULT DETECTED" if fluid_level_fault else "NORMAL"}

System Health Score: {health_score:.2f}%

Maintenance Recommendations:
"""

if pressure_fault:
    report += "\n- Inspect hydraulic pressure and possible leakage."

if temperature_fault:
    report += "\n- Inspect hydraulic cooling system and fluid condition."

if fluid_level_fault:
    report += "\n- Check hydraulic fluid level and possible leakage."

if not (pressure_fault or temperature_fault or fluid_level_fault):
    report += "\n- No maintenance action indicated by simulated data."

report += "\n\nEnd of Report."

with open("hydraulic_health_report.txt", "w") as file:
    file.write(report)

print("\nHealth report saved successfully!")

print("\n========== SENSOR STATUS SUMMARY ==========")

if pressure_fault:
    print("Hydraulic Pressure: FAULT DETECTED")
else:
    print("Hydraulic Pressure: NORMAL")

if temperature_fault:
    print("Hydraulic Temperature: FAULT DETECTED")
else:
    print("Hydraulic Temperature: NORMAL")

if fluid_level_fault:
    print("Hydraulic Fluid Level: FAULT DETECTED")
else:
    print("Hydraulic Fluid Level: NORMAL")

print("============================================")


print("\n========== OVERALL SYSTEM HEALTH ==========")

total_faults = 0

if pressure_fault:
    total_faults += 1

if temperature_fault:
    total_faults += 1

if fluid_level_fault:
    total_faults += 1

if total_faults == 0:
    print("SYSTEM STATUS: HEALTHY")

elif total_faults == 1:
    print("SYSTEM STATUS: WARNING")

else:
    print("SYSTEM STATUS: CRITICAL")

print("Total Faults Detected:", total_faults)

print("===========================================")

print("\n========== MAINTENANCE RECOMMENDATIONS ==========")

if pressure_fault:
    print("- Inspect hydraulic pressure levels.")
    print("- Check for possible leakage or pump problems.")

if temperature_fault:
    print("- Inspect hydraulic fluid temperature.")
    print("- Check the cooling system.")

if fluid_level_fault:
    print("- Check hydraulic fluid quantity.")
    print("- Inspect for possible fluid leakage.")

if total_faults == 0:
    print("No immediate maintenance action required.")
    print("Continue routine system monitoring.")

print("=================================================")

from datetime import datetime

print("\n")
print("==============================================")
print("       AIRCRAFT HYDRAULIC SYSTEM REPORT")
print("==============================================")

current_time = datetime.now()

print("Report Generated:", current_time.strftime("%d-%m-%Y %H:%M:%S"))

print("System: Aircraft Hydraulic System")

print("Total Sensors Monitored: 3")

print("Total Faults:", total_faults)

print("Final System Condition:")

if total_faults == 0:
    print("HEALTHY")

elif total_faults == 1:
    print("WARNING")

else:
    print("CRITICAL")

print("==============================================")
print("       END OF MAINTENANCE REPORT")
print("==============================================")

report = f"""
AIRCRAFT HYDRAULIC SYSTEM
MAINTENANCE REPORT
================================

Report Date: {current_time}

Pressure Fault: {pressure_fault}
Temperature Fault: {temperature_fault}
Fluid Level Fault: {fluid_level_fault}

Total Faults Detected: {total_faults}

Overall System Condition:
{"HEALTHY" if total_faults == 0 else "WARNING" if total_faults == 1 else "CRITICAL"}

================================
END OF REPORT
"""

with open("Aircraft_Health_Report.txt", "w") as file:
    file.write(report)

print("\nMaintenance report saved successfully!")

print("\n========== PROJECT VALIDATION ==========")

test_cases = [
    (False, False, False, "HEALTHY"),
    (True, False, False, "WARNING"),
    (True, True, False, "CRITICAL"),
    (True, True, True, "CRITICAL")
]

for pressure, temperature, fluid, expected in test_cases:

    faults = sum([pressure, temperature, fluid])

    if faults == 0:
        result = "HEALTHY"
    elif faults == 1:
        result = "WARNING"
    else:
        result = "CRITICAL"

    if result == expected:
        print("TEST PASSED:", result)
    else:
        print("TEST FAILED")

print("=========================================")