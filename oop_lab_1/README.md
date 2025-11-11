# Lab: CSV Data Processing with OOP & Lambdas

## Lab Overview  
In this lab we implement a Python program to read a `Cities.csv` data file, and then use object-oriented and lambda techniques to:  
- filter city records based on conditions,  
- aggregate numeric values (e.g., average or max temperature),  
- demonstrate use of lambdas for concise functions, rather than only procedural code.  
The goal is to practice OOP fundamentals and lambdas in a real-data scenario.


### File Descriptions  
- **`Cities.csv`**: Contains city records; ensure columns match `city`, `country`, `temperature`.  
- **`process_cities.py`**: Contains class definitions and functions:  
  - A `City` class (or similar) to represent each record (for OOP practice).  
  - Filter and aggregate functions that use lambdas (e.g., `filter(lambda …)`, `aggregate(lambda …)`).  
  - Code that prints: first 5 cities; average temperature overall; the list of cities in Germany; the list in Spain with temperature > 12°C; count of unique countries; average temperature in Germany; max temperature in Italy.  
- **`README.md`**: The documentation file you’re viewing now.

## How to Run  
1. Ensure you have **Python 3** installed.  
2. Place `Cities.csv` and `process_cities.py` in the same directory.  
3. Open a terminal in that directory (or Git Bash), then run:  
   ```bash
   python process_cities.py

