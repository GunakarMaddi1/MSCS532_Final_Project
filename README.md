# MSCS532_Final_Project: Optimization in High-Performance Computing

This project demonstrates the impact of data locality optimization in improving performance. The implementation compares three different approaches:

Random memory access (poor locality)
Sequential access (better locality)
NumPy vectorized computation (optimized approach)

# Files Included
Gunakar_Maddi_Final_project.py

Contains the complete implementation, benchmarking logic, and performance graph.

# How to Run (Google Colab )
Open Google Colab
Click on New Notebook
Copy the entire code from hpc_optimization.py
Paste it into a single code cell
Click Run

# Expected Output
Console output showing execution time for:
Random Access
Sequential Access
NumPy Optimized
A bar graph comparing performance across all three methods

# What This Demonstrates
Random access leads to poor performance due to inefficient memory usage
Sequential access improves performance using better cache utilization
NumPy provides the best performance using optimized low-level operations

# Notes
The dataset size is large to simulate real-world workloads
Execution time may vary slightly depending on system load
The overall trend (NumPy fastest, random slowest) will remain consistent