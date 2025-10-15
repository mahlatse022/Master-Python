# Ask the user to enter today's temperature
temperature = input("What is the temperature today? ")

# Convert the user input from string to integer
temperature = int(temperature)

# Check different temperature ranges
if temperature <= 10:
    # If temperature is 10°C or below, it's cold
    print("It's a cold day, wear warm clothes.")
elif temperature > 10 and temperature <= 17:
    # Between 11°C and 17°C — cool and pleasant
    print("Today's weather is pleasant but slightly cool; light sweater weather.")
elif temperature > 17 and temperature <= 25:
    # Between 18°C and 25°C — comfortable weather
    print("It's a lovely day!")
else:
    # Anything above 25°C — hot weather
    print("It's a hot day, drink plenty of water.")
