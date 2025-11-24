Personal Carbon Footprint Calculator

1. Overview and Purpose

This is a simple, command-line utility (CLI) built in Python 3.x to estimate an individual's annual carbon dioxide equivalent ($\text{CO}_2\text{e}$) footprint.

It calculates emissions based on user input across five main categories:

Home Energy (Electricity)

Personal Transportation (Fuel)

Air Travel (Flights)

Diet (Meat, Vegetarian, Vegan)

Waste Production

The final output is a consolidated annual footprint in kilograms ($\text{kg}$) and metric tons (t) of $\text{CO}_2\text{e}$.

2. Quick Start

Prerequisites

Python 3.x must be installed.

Run Instructions

Clone the Repository (Optional):

git clone [YOUR_REPOSITORY_URL]
cd personal-carbon-calculator


Execute the Script:

python carbon_calculator.py


Input: The application will prompt you for your usage data (e.g., monthly $\text{kWh}$, annual fuel liters, flight $\text{km}$).

3. Features

Multi-Category Calculation: Covers Energy, Travel, Diet, and Waste.

Simple CLI: Uses prompts for easy user interaction.

Input Validation: Ensures only numerical data is accepted for calculations.

4. Testing Example

To verify the calculation:

Category

Input Value

Expected $\text{CO}_2\text{e}$ ($\text{kg}$/yr)

Electricity

500 $\text{kWh}$/month

$4200.00$

Vehicle

1000 litres petrol/year

$2310.00$

Flights

1000 $\text{km}$ Domestic + 5000 $\text{km}$ Int'l

$1150.00$

Diet

vegetarian

$1500.00$

Waste

1 can/week

$5200.00$

TOTAL



$14360.00$ $\text{kg } \text{CO}_2\text{e}$