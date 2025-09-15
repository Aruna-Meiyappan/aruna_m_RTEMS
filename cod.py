import time
import random
import matplotlib.pyplot as plt

# Dummy data generator (simulates DHT11)
def read_dht11_data():
    humidity = round(random.uniform(30.0, 90.0), 2)
    temperature = round(random.uniform(20.0, 40.0), 2)
    return humidity, temperature

plt.ion()
fig, (ax1, ax2) = plt.subplots(2, 1)
fig.suptitle('Real-Time Humidity & Temperature Monitor (Current Value Only)')

for _ in range(50):  # Simulate 50 data points
    hum, temp = read_dht11_data()
    curr_time = time.strftime("%H:%M:%S")

    ax1.clear()
    ax2.clear()

    ax1.plot([curr_time], [hum], 'bo', label=f'Humidity: {hum} %')
    ax2.plot([curr_time], [temp], 'ro', label=f'Temperature: {temp} °C')

    ax1.set_ylabel("Humidity (%)")
    ax2.set_ylabel("Temperature (°C)")
    ax2.set_xlabel("Time")

    ax1.set_ylim(30, 90)
    ax2.set_ylim(20, 40)

    ax1.legend(loc="upper right")
    ax2.legend(loc="upper right")

    plt.pause(1)

plt.ioff()
plt.show()
