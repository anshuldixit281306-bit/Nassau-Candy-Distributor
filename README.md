🍬 Nassau Candy – Route Efficiency Dashboard

An interactive data analytics dashboard built using Python, Streamlit, Pandas, and Plotly to analyze factory-to-customer shipping routes, shipping lead times, and delivery efficiency for Nassau Candy Distributor.

📌 Project Overview

The Nassau Candy Route Efficiency Dashboard helps analyze shipping performance across different factories, states, regions, and shipping modes.

The dashboard provides insights into route efficiency, shipping delays, geographical distribution, and delivery performance to help identify bottlenecks and improve logistics operations.

🎯 Key Features

1. Interactive Filters

- Order date range selection
- Region filter
- State / Province filter
- Shipping mode filter
- Lead-time delay threshold adjustment

2. Route Efficiency Overview

- Total shipments
- Average shipping lead time
- Delayed shipments
- Delay rate
- Top 10 most efficient shipping routes
- Bottom 10 least efficient shipping routes

3. Geographic Shipping Map

- US state-level shipping visualization
- Average shipping lead time by state
- Shipment volume by state
- Interactive geographic heatmap

4. Shipping Mode Comparison

- Compare shipping lead times across shipping methods
- Box plot visualization
- Identify variations in delivery performance

5. Route Drill-Down

- Order-level shipping information
- Factory details
- State / Province information
- Shipping dates and lead times
- Sales information

🛠️ Technologies Used

Technology| Purpose
Python 3.11| Programming language
Streamlit| Interactive dashboard development
Pandas| Data cleaning and manipulation
Plotly Express| Interactive charts and maps

📂 Project Structure

Nassau-Candy-Dashboard/
│
├── app.py
├── requirements.txt
├── README.md
└── Nassau Candy Distributor.csv

⚙️ Installation and Setup

Step 1: Install Python

Install Python 3.11 or a compatible version.

Step 2: Clone the Repository

git clone <your-repository-url>

Step 3: Navigate to the Project Folder

cd Nassau-Candy-Dashboard

Step 4: Install Dependencies

pip install -r requirements.txt

Step 5: Run the Application

streamlit run app.py

The dashboard will open in your default web browser.

📦 Requirements

The project dependencies are listed in "requirements.txt":

streamlit
pandas
plotly

📊 Key Business Metrics

- Total Shipments: Total number of shipments in the selected dataset.
- Average Lead Time: Average number of days between order date and ship date.
- Delayed Shipments: Shipments exceeding the selected lead-time threshold.
- Delay Rate: Percentage of shipments classified as delayed.
- Route Efficiency: Comparison of average shipping lead times across factory-to-state routes.

📁 Dataset

The dashboard uses the dataset:

"Nassau Candy Distributor.csv"

The dataset should contain relevant columns such as:

- Row ID
- Order ID
- Order Date
- Ship Date
- Product Name
- Region
- State/Province
- Ship Mode
- Sales

Note: The dataset must be placed in the project root directory for the application to load it correctly.

🚀 Future Enhancements

- Predictive analysis for shipping delays
- Advanced route optimization
- Factory performance comparison
- Monthly and yearly shipping trends
- Interactive KPI reports
- Improved geographic visualizations

👨‍💻 Author

Project: Nassau Candy – Route Efficiency Dashboard

Developed using: Python, Streamlit, Pandas, and Plotly.

📄 License

This project is intended for educational and analytical purposes.
