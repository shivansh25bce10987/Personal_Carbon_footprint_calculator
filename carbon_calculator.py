# carbon_calculator.py

# Approximate global/US average emission factors (kg CO2e per unit)
# Note: Factors vary widely by location and source.
EMISSION_FACTORS = {
    'ELECTRICITY_KWH': 0.7,   # kg CO2e per kWh (check local utility data for accuracy)
    'PETROL_LITRE': 2.31,    # kg CO2e per litre
    'DIESEL_LITRE': 2.68,    # kg CO2e per litre
    'BUS_KM': 0.05,          # kg CO2e per km
    'FLIGHT_DOMESTIC_KM': 0.15, # kg CO2e per km
    'FLIGHT_INTERNATIONAL_KM': 0.20, # kg CO2e per km
    'DIET_MEAT': 2500,       # kg CO2e per year (estimated additional for mixed diet)
    'DIET_VEGETARIAN': 1500, # kg CO2e per year (estimated additional)
    'DIET_VEGAN': 1000,      # kg CO2e per year (estimated additional)
    'WASTE_PER_CAN': 100     # kg CO2e per week per full garbage can (simplified)
}

def get_user_input(prompt, type_func=float):
    """Helper function to safely get user input."""
    while True:
        try:
            return type_func(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculate_footprint():
    """Calculates an estimated annual carbon footprint based on user inputs."""
    total_footprint = 0
    print("--- Personal Environmental Impact Calculator ---")

    # 1. Home Energy (Electricity)
    print("\n--- Home Energy ---")
    kwh_per_month = get_user_input("Enter average monthly electricity usage in kWh: ")
    electricity_annual = kwh_per_month * 12 * EMISSION_FACTORS['ELECTRICITY_KWH']
    total_footprint += electricity_annual
    print(f"  Electricity emissions: {electricity_annual:.2f} kg CO2e/year")

    # 2. Transportation (Personal Vehicle)
    print("\n--- Transportation (Vehicle) ---")
    fuel_type = input("Enter fuel type (petrol/diesel) or 'none': ").lower()
    if fuel_type in ['petrol', 'diesel']:
        litres_per_year = get_user_input(f"Enter annual {fuel_type} usage in litres: ")
        factor_key = 'PETROL_LITRE' if fuel_type == 'petrol' else 'DIESEL_LITRE'
        transport_annual = litres_per_year * EMISSION_FACTORS[factor_key]
        total_footprint += transport_annual
        print(f"  Vehicle emissions: {transport_annual:.2f} kg CO2e/year")
    else:
        print("  Skipping vehicle calculation.")

    # 3. Flights
    print("\n--- Flights ---")
    domestic_km = get_user_input("Enter total annual domestic flight distance in km: ")
    international_km = get_user_input("Enter total annual international flight distance in km: ")
    flights_annual = (domestic_km * EMISSION_FACTORS['FLIGHT_DOMESTIC_KM']) + \
                     (international_km * EMISSION_FACTORS['FLIGHT_INTERNATIONAL_KM'])
    total_footprint += flights_annual
    print(f"  Flight emissions: {flights_annual:.2f} kg CO2e/year")

    # 4. Diet
    print("\n--- Diet ---")
    diet_choice = input("Choose your diet (meat/vegetarian/vegan): ").lower()
    if diet_choice in ['meat', 'vegetarian', 'vegan']:
        factor_key = f"DIET_{diet_choice.upper()}"
        total_footprint += EMISSION_FACTORS[factor_key]
        print(f"  Dietary emissions: {EMISSION_FACTORS[factor_key]} kg CO2e/year")
    else:
        print("  Invalid diet choice, using default meat diet average.")
        total_footprint += EMISSION_FACTORS['DIET_MEAT']

    # 5. Waste (Simplified)
    print("\n--- Waste ---")
    cans_per_week = get_user_input("Enter number of full garbage cans produced per week (e.g., 1.5): ")
    waste_annual = cans_per_week * 52 * EMISSION_FACTORS['WASTE_PER_CAN']
    total_footprint += waste_annual
    print(f"  Waste emissions: {waste_annual:.2f} kg CO2e/year")

    # Summary
    print("\n--- Calculation Complete ---")
    print(f"Your estimated total annual carbon footprint is: {total_footprint:.2f} kg CO2e")
    print(f"This is approximately {total_footprint / 1000:.2f} metric tons of CO2e per year.")

if __name__ == "__main__":
    calculate_footprint()
