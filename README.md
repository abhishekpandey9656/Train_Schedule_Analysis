# Train Schedule Analysis and Interactive Route Enquiry System

## Project Overview
This project is a Python-based railway data analysis and train enquiry application. It analyzes Indian railway schedule data and provides an interactive interface to search for direct trains between two stations.

The application is developed using Python, Pandas and Streamlit.

## Project Objectives
- Understand and analyze railway schedule data.
- Clean and preprocess the dataset.
- Perform exploratory data analysis.
- Identify the busiest railway stations.
- Analyze train routes and journey distances.
- Build an interactive direct train enquiry system.

## Technologies Used
- Python
- Pandas
- Streamlit
- Matplotlib
- VS Code

## Dataset Information
- Total Records: 186,074
- Total Train Numbers: 11,113
- Dataset Columns: 12
- Dataset Format: CSV

## Project Features

### 1. Home Dashboard
Displays railway dataset statistics, including total records, trains and stations.

### 2. Train Enquiry System
- Select source and destination stations.
- Search for available direct trains.
- View train numbers, departure times, arrival times and estimated journey duration.
- Download search results in CSV format.

### 3. Data Analytics
- Top 10 busiest railway stations.
- Station-wise train frequency.
- Route distance distribution.
- Short, medium and long route classification.

### 4. About Page
Provides project objectives, technologies, dataset information and application features.

## Project Structure

```text
Train_Analysis_Project/
│
├── Dataset1.csv
├── verified_train_schedule.csv
│
├── level1_basic_analysis.py
├── level2_data_processing.py
├── level3_data_quality.py
├── level4_eda.py
├── level5_advanced_analysis.py
├── level6_train_enquiry.py
│
├── app.py
├── README.md
│
└── Output CSV files and charts
```

## How to Run the Project

1. Install Python.
2. Install required libraries:

```bash
pip install pandas streamlit matplotlib
```

3. Open the project folder in VS Code.
4. Run the application:

```bash
python -m streamlit run app.py
```

5. Open the local URL displayed in the terminal.

## Important Note
This application uses a static railway timetable dataset. It provides schedule-based enquiry and analysis, not live train tracking, real-time delay information or seat availability.

## Conclusion
This project demonstrates data preprocessing, data analysis, visualization and interactive application development using Python.