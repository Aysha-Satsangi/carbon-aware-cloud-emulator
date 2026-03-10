# Carbon Aware Cloud Deployment Emulator

This project simulates carbon-aware cloud scheduling policies using a trace-driven emulator.

## Features

- Synthetic workload generation
- Carbon intensity forecasting input
- Multi-policy scheduling
- Carbon / cost / latency evaluation

## Policies Implemented

- Carbon-first
- Cost-first
- Latency-first
- Hybrid multi-objective policy

## How to Run

1. Install dependencies

pip install -r requirements.txt

2. Run simulation

python run_simulation.py

3. Enter number of jobs

Example:
Enter number of jobs: 500

## Output

The emulator prints:

- carbon emissions
- cost
- latency
- region distribution
- final comparison table

## Author

Aysha 
M.Tech Project
