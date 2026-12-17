import random
# Creating variables for important temperatures
OPTIMAL_MAX = 80
OPTIMAL_MIN = 50
CRITICAL_TEMPERATURE = 140
SENSOR_MIN = 0
SENSOR_MAX = 145
# Number of readings per status
counts = {"hot": 0, "cold": 0, "optimal": 0}
# Checking wheter the temperature is hot,cold or optimal and ten adding it to our dictionary
def check_server_temperature(temperature):
    if temperature >= OPTIMAL_MAX:
        return "hot"
    elif OPTIMAL_MIN <= temperature < OPTIMAL_MAX:
        return "optimal"
    else:
        return "cold"

# Simulationiously ask for server temperature
# while True:
# user_response = input("Enter current server temperature: ")
# numerical_temperature = int(user_response)
# print(check_server_temperature(numerical_temperature))

# Get a sample of server temperature and check what they were and if they were okay
sample_size = 10
rendered_server_temperature = []
for i in range(sample_size):
    temp = random.randint(SENSOR_MIN, SENSOR_MAX)
    status = check_server_temperature(temp)
    counts[status] += 1
    rendered_server_temperature.append(temp)
    print(f"The temperature is: {temp}")
    if temp >= CRITICAL_TEMPERATURE:
        # Breaks the cycle if the temperature is too critical
        print(f"CRITICAL ERROR: SYSTEM SHUTDOWN")
        break
    else:
        print(f"Status: {status}")

# Get average server temperature and total alerts
average = sum(rendered_server_temperature) / (counts['hot'] + counts['cold'] + counts['optimal'])
print(f"The average server temperature is: {average:.1f}")
print(f"Hot alerts: {counts['hot']}")
print(f"Cold alerts: {counts['cold']}")
print(f"Optimal alerts: {counts['optimal']}")