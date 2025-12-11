# Patient Admission Trends Dashboard

This Streamlit application analyzes patient admission trends from a hospital dataset.

## Features

1. Upload a CSV file containing hospital data.
2. Preview the head and tail of the data.
3. Display statistical summary of numerical columns.
4. Calculate and display the number of admissions per month.
5. Visualize monthly admissions with a bar chart.

## Requirements

- Python 3.7+
- streamlit
- pandas

## Installation

1. Clone or download this repository.
2. Install dependencies: `pip install -r requirements.txt`

## Usage

Run the application with: `streamlit run main.py`

Then, open the provided URL in your browser, upload a CSV file with an 'Admission Date' column, and explore the dashboard.

## Dataset Format

The CSV should have a column named 'Admission Date' in a parseable date format (e.g., YYYY-MM-DD).