# Lists of cities per country
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

# Ask the user to enter two cities
city1 = input("Enter the first city: ")
city2 = input("Enter the second city: ")

# Function to determine the country of a city
def get_country(city):
    if city in Australia:
        return "Australia"
    elif city in UAE:
        return "UAE"
    elif city in India:
        return "India"
    else:
        return None

# Get countries for both cities
country1 = get_country(city1)
country2 = get_country(city2)

# Check if both cities belong to the same country
if country1 is None or country2 is None:
    print("One or both cities are not in the list.")
elif country1 == country2:
    print(f"{city1} and {city2} belong to the same country: {country1}")
else:
    print(f"{city1} and {city2} do not belong to the same country.")