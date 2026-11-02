
import numpy as np

# IoT Sensor Data Analysis
sensor_data = np.array([24.5, 25.1, 26.3, 27.0, 28.2,
                        29.1, 27.8, 26.5, 25.7, 30.2])

print("Sensor Data:", sensor_data)

print("Mean       :", round(np.mean(sensor_data), 2))
print("Median     :", round(np.median(sensor_data), 2))
print("Minimum    :", np.min(sensor_data))
print("Maximum    :", np.max(sensor_data))
print("Std. Dev.  :", round(np.std(sensor_data), 2))

# User-defined threshold
threshold = float(input("Enter threshold value: "))

high_values = sensor_data[sensor_data > threshold]

print("Values above threshold:", high_values)
print("Total high readings:", len(high_values))

# Temperature status
if np.max(sensor_data) > threshold:
    print("Status: High Temperature Alert!")
else:
    print("Status: Normal Temperature")
