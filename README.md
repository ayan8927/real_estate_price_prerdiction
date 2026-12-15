# 🏠 Real Estate Price Prediction System Using Python

## 📌 Project Introduction

The Real Estate Price Prediction System is a Python-based web application developed using Streamlit to estimate the market value of residential properties.

The application provides a simple, interactive, and user-friendly interface that allows users to estimate property prices based on various property-related factors such as location, property type, area, number of bedrooms, bathrooms, parking availability, and property age.

The system uses predefined location-based pricing and rule-based calculation techniques to generate an estimated property value. It also displays the estimated price per square foot, minimum and maximum estimated prices, price comparison charts, and property summaries.

This project demonstrates the practical implementation of Python programming, Streamlit web application development, data handling using Pandas, and custom CSS styling.

## 🎯 Project Objectives

- To develop a user-friendly Real Estate Price Prediction System using Python.
- To estimate residential property prices based on different property characteristics.
- To understand the impact of location and property features on estimated property values.
- To provide an interactive web interface for property price estimation.
- To display property valuation results through charts, metrics, and summaries.
- To implement Python programming and data visualization concepts in a real-world application.

## ✨ Features

1. **Home Dashboard:** Provides an introduction to the system and highlights its main features.

2. **Property Price Prediction:** Estimates property prices based on user-provided property information.

3. **Location-Based Pricing:** Supports six locations: Kolkata, Howrah, New Town, Salt Lake, Rajarhat, and Dum Dum.

4. **Multiple Property Types:** Supports Apartment, Villa, and Independent House.

5. **Property Details Input:** Accepts area, bedrooms, bathrooms, floor number, parking availability, and property age.

6. **Instant Price Estimation:** Calculates the estimated property market value based on predefined pricing rules.

7. **Price Per Square Foot:** Displays the estimated price per square foot.

8. **Estimated Price Range:** Shows minimum and maximum estimated property prices.

9. **Price Comparison Chart:** Visualizes the minimum, predicted, and maximum estimated prices using a bar chart.

10. **Property Summary:** Displays all entered property details in a structured table.

11. **Featured Properties:** Shows sample properties with their locations, property types, areas, and prices.

12. **Custom User Interface:** Uses CSS styling to provide a modern, clean, and responsive design.

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Web Framework:** Streamlit
- **Data Handling:** Pandas
- **Frontend Styling:** CSS
- **Data Visualization:** Streamlit Bar Chart
- **Development Environment:** Visual Studio Code
- **Libraries:** streamlit, pandas

## ⚙️ How to Run the Project

Follow these steps to run the project on your computer:

1. Install Python on your computer.
2. Download or clone the project repository.
3. Open the project folder in Visual Studio Code.
4. Open the terminal.
5. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

6. Run the application using:

   ```bash
   streamlit run app.py
   ```

7. The application will open in your default web browser.
8. Navigate through the Home, Price Predictor, Properties, and About sections.
9. Enter property details and click the Predict Property Price button to view the estimated property value.

## 💻 Application Modules

The system provides four main modules:

- **Home:** Introduces the project and displays its key features.
- **Price Predictor:** Accepts property details and calculates estimated prices.
- **Properties:** Displays sample properties and supported locations.
- **About:** Provides project information and details about the technologies used.

## 🧮 Price Prediction Method

The system uses a predefined rule-based pricing formula.

**Estimated Property Price = Property Area × Adjusted Price per Square Foot**

The adjusted price per square foot is calculated using:

- Location-based base price.
- Property type adjustment.
- Number of bedrooms.
- Number of bathrooms.
- Parking availability.
- Property age.

The system generates an estimated property value and displays a price range between 90% and 110% of the estimated value.

**Note:** The current version uses predefined pricing rules and is not based on a trained Machine Learning model. The displayed price is an estimate, not an official market valuation.

## 📚 Learning Outcomes

Through this project, I gained practical knowledge of:

- Python programming and application development.
- Building interactive web applications using Streamlit.
- Data handling and presentation using Pandas.
- Creating user interfaces with custom CSS.
- Implementing conditional statements and calculation logic.
- Developing location-based price estimation systems.
- Creating charts and presenting data visually.
- Organizing a Python project into manageable components.

## 🔮 Future Improvements

- Integration of Machine Learning algorithms for more data-driven price predictions.
- Integration of MySQL or SQLite database for storing property information.
- Addition of more cities and locations.
- Property search and comparison functionality.
- Historical property price analysis.
- Interactive maps for property locations.
- User authentication and admin dashboard.
- PDF report generation for predicted property prices.
- Improved prediction accuracy using real estate datasets.

## 👨‍💻 Author

**Ayan Sarkar**

B.Tech CSE (AI & ML) Student

GitHub: [Add Your GitHub Profile Link]

## 🔗 Project Repository

https://github.com/ayan8927/real_estate_price_prerdiction

⭐ If you find this project interesting, feel free to explore the repository!
