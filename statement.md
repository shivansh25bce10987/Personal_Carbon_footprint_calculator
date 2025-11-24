Project Statement: Personal Carbon Footprint Calculator

1. Problem Statement

In the context of growing global climate awareness, individuals often lack a simple, accessible tool to quantify their personal contribution to greenhouse gas emissions. While the environmental impact of major corporations is often highlighted, the cumulative effect of personal consumption choices (energy, travel, food, and waste) is significant but difficult for the average person to visualize or track. The problem is the need for a non-intrusive, immediate feedback mechanism that converts daily life activities into a measurable environmental metric ($\text{CO}_2\text{e}$). This visibility is essential to inform and motivate behavioural change toward sustainable practices.

2. Scope of the Project

The scope of this project is limited to developing a command-line application that calculates an estimated annual carbon footprint based on pre-defined, average emission factors.

Inclusions:

Calculation of $\text{CO}_2\text{e}$ from five primary, well-documented personal consumption categories.

Basic input validation to ensure numeric data is entered correctly.

Clear output detailing the final annual footprint.

Exclusions (Future Enhancements):

Database or Storage: No persistence layer for storing user history or profiles.

Geographic Specificity: Emissions factors are global/US averages and are not localized to the user's region or utility provider.

Advanced Categories: Does not include emissions from clothing, financial investments, or imported goods (embodied carbon).

Graphical User Interface (GUI): Remains a text-based, command-line application.

3. Target Users

The application is designed for the following users:

Environmentally Conscious Individuals: People actively seeking to reduce their environmental impact and needing a baseline measurement.

Students and Researchers: Users who require a quick, simplified model for educational demonstrations or initial research.

Policy Advocates: Individuals or groups needing easy-to-understand data to illustrate the potential impact of personal choices.

4. High-Level Features

The calculator provides the following core functional capabilities:

Energy Footprint: Calculate $\text{CO}_2\text{e}$ from monthly household electricity consumption.

Travel Footprint: Determine $\text{CO}_2\text{e}$ from annual fuel (petrol/diesel) usage and domestic/international flight distances.

Dietary Footprint: Apply estimated $\text{CO}_2\text{e}$ factors based on the user's primary diet choice (e.g., meat, vegetarian, vegan).

Waste Footprint: Estimate $\text{CO}_2\text{e}$ from weekly household waste generation.

Total Summary: Aggregate the results from all categories into a single, annual total in $\text{kg } \text{CO}_2\text{e}$ and metric tons.