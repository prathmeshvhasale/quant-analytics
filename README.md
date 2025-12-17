README – Real-Time Quant Analytics Dashboard

This project is a real-time quantitative analytics dashboard built as part of the Quantitative Developer Intern evaluation. The objective of the project is to demonstrate an end-to-end analytics system starting from live market data ingestion to statistical analysis and interactive visualization.

The application connects to the Binance WebSocket stream to receive live tick-level market data for selected trading symbols. This data is continuously stored, processed, resampled into different timeframes, and used to compute key quantitative analytics that are commonly used in statistical arbitrage and trading research.

The system is designed to run locally and focuses on correctness, clarity, and modular design rather than production-scale deployment.

● What the application does

– Live data ingestion
– Consumes real-time tick data from Binance WebSocket streams
– Each tick contains timestamp, symbol, trade price, and trade quantity
– Data is ingested continuously in the background

– Data storage
– All incoming tick data is stored in a local SQLite database
– Enables persistence, resampling, and historical analytics

– Resampling
– Raw tick data is resampled into 1 second, 1 minute, and 5 minute intervals
– For each timeframe, OHLC prices, mean price, and volume are computed

– Quantitative analytics
– OLS hedge ratio between two selected symbols
– Price spread based on the hedge ratio
– Z-score of the spread
– Rolling correlation between the two assets
– Augmented Dickey-Fuller (ADF) test to check stationarity of the spread
– Some analytics may initially show N/A due to insufficient data, which is expected behavior

– Alerts
– A rule-based alert system monitors the z-score in real time
– Alerts are triggered when the absolute z-score crosses a user-defined threshold
– Alerts are displayed directly on the dashboard

– Visualization
– Analytics are displayed on an interactive Streamlit dashboard
– Plotly charts are used for price, spread, z-score, and correlation visualization
– The dashboard updates automatically and supports user interaction

– Data export
– Processed analytics data can be downloaded as a CSV file from the dashboard

● Technology used

– Programming language: Python
– Frontend framework: Streamlit
– Visualization library: Plotly
– Data handling: Pandas and NumPy
– Analytics libraries: Statsmodels and SciPy
– Database: SQLite
– Data source: Binance WebSocket API

– The application is intended to be executed locally

● Project structure

– backend folder contains all core logic including data ingestion, storage, resampling, analytics, and alerts
– app.py is the main Streamlit application file
– requirements.txt contains all required dependencies
– README.md contains project documentation
– architecture_diagram.png provides a visual overview of the system architecture

● How to run the project

– Clone the repository from GitHub
– Create and activate a Python virtual environment
– Install all dependencies using requirements.txt
– Run the application using the Streamlit command

– To start the system, first activate the virtual environment using "venv\Scripts\activate" and then run the application using "streamlit run app.py"

– Once started, the dashboard opens in the browser at localhost and begins updating with live data

● How to use the dashboard

– Select two trading symbols from the sidebar
– Choose the resampling timeframe (1 second, 1 minute, or 5 minutes)
– Adjust the rolling window for correlation analysis
– Set the z-score alert threshold
– Observe live charts and analytics updating automatically
– Download processed analytics data as a CSV file when required

– Any change in controls immediately updates charts and metrics on the screen

● Design considerations

– The system is built using modular components to ensure loose coupling
– Each layer (ingestion, storage, analytics, visualization) is clearly separated
– The design allows easy extension to additional analytics or data sources
– The primary focus is clarity, correctness, and maintainability rather than premature optimization

Author
Prathmesh Vhasale