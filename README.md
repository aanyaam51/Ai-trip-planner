# AI Trip Planner
A rule-based Python learning project for **2026CSAE100 – Computational Thinking and Programming** . Uses Python's standard library (`csv`, `datetime`) with no external APIs or packages.

## Team Members
* **Divisha Singh** (`S26CSEU3617`) - [@DivishaSinghh](https://github.com/DivishaSinghh) - Team Leader & Project Integration
* **Ishant Agarwal** (`S26CSEU2772`) - [@ishantagarwal2727](https://github.com/ishantagarwal2727) - Python Development & Recommendation Logic
* **Aanya Maurya** (`S26CSEU3615`) - [@aanyaam51](https://github.com/aanyaam51) - Destination Research & Budget Calculation
* **Khaitan Saini** (`S26CSEU2735`) - [@Khaitan42saini-glitch](https://github.com/Khaitan42saini-glitch) - Itinerary Generation & CSV Handling
* **Piyush Sharma** (`S26CSEU2756`) - [@Piyushsharmaa-o516](https://github.com/Piysuhsharmaa-o516) - Testing, Input Validation & Documentation
  
## Run Instructions
1. Extract the folder and open it in VS Code or a terminal.
2. Run the main application:
   ```bash
   python trip_planner.py
   ```
   *(On Windows, you can also run `py trip_planner.py`.)*
3. Run the automated verification checks:
   ```bash
   python test_trip_planner.py
   ```

## Demo Walkthrough
* Choose `1` (Plan a trip)
* Enter budget: `10000`
* Enter days: `3`
* Enter preference: `heritage`
* Select destination: `1` (Agra — Rs 5,250, Score 79.0/100, Remaining Rs 4,750)
* Save trip: `y` (creates/appends to `trips.csv`)
* Choose `2` (View saved trips) and `3` (Exit)

## Notes
* All costs are illustrative per-person INR estimates starting from Delhi, not live travel bookings.
* `sample_trips.csv` is example data; running the app writes to `trips.csv`.
* Acknowledgment: ChatGPT assisted with initial scaffolding; team members reviewed, adapted, and verified all submitted files.
