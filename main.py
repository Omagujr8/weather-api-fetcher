from weather import get_weather


cities = city.split(",")

for c in cities:
    get_weather(c.strip())
    
def main():
    print("Weather App")
    print("------------------")

    while True:
        city = input("\nEnter city name (or 'q' to quit): ")

        if city.lower() == 'q':
            print("👋 Goodbye!")
            break

        if not city.strip():
            print("Please enter a valid city name.")
            continue

        get_weather(city)


if __name__ == "__main__":
    main()