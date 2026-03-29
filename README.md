# Balanced Courier Assignment System

## What This Project Does
**Balanced Courier Assignment System** is designed to intelligently distribute delivery stops among drivers, prioritizing urgent deliveries and keeping workloads fair.

**Input Columns:**
- `LocationID`: a distinct identifier for each stop
- `Distance`: numeric or word-based (e.g., "seven", "18 km")
- `Priority`: High, Medium, or Low

**Main Objective:**
- Allocate all stops to three drivers so that:
  - The most urgent deliveries are completed first
  - Each driver covers a similar distance overall
  - Any missing or invalid distances are skipped and recorded
  - The output provides a clear breakdown for each driver

## How the Solution Operates
1. **Importing Data:**
   - Load and sanitize the CSV file from the `samples` folder
   - Convert any word-based distances to numeric values
   - Exclude and log any rows with missing or invalid distances (see `ignoredrows.txt`)
2. **Organizing Stops:**
   - Arrange by urgency (priority)
   - Within each priority, sort by distance (either smallest or largest first, depending on the method)
3. **Distributing Work:**
   - Assign each stop to the driver with the least total distance at that moment
   - This ensures a fair workload and prevents one driver from getting all the long trips
4. **Balancing Approaches:**
   - Three methods are compared:
     - **Quick Assign:** Assigns the shortest stops first
     - **Priority Sorter:** Assigns the longest stops first
     - **Fair Share:** Uses Priority Sorter to achieve the best balance
   - The plan with the smallest gap between the longest and shortest total distances is selected

## Assignment Techniques
### Quick Assign
- **Method:** Assign each new stop to the driver with the lowest current distance
- **Benefit:** Simple, quick, and respects urgency
- **Limitation:** If the longest stops come last, balance may be poor
### Priority Sorter
- **Method:** Assigns the longest stops first to the driver with the lowest total
- **Benefit:** Prevents one driver from being overloaded with long trips
- **Effect:** Usually achieves better balance than Quick Assign
### Fair Share
- **Method:** Uses Priority Sorter as a guide to get the best possible balance
- **Benefit:** Minimizes the difference between drivers
- **Best for:** Three drivers and moderate-sized delivery lists

## Why Priority Sorter Is Effective
- Assigning the longest stops first keeps the workload even
- Handles priorities and different distance formats
- Efficient for up to hundreds of stops
- Can be adapted for more drivers or weighted priorities

## Execution Steps
1. Load and clean the data from `samples`
2. Sort by urgency and distance
3. Assign stops using all three techniques
4. Calculate the difference between the longest and shortest totals
5. Select the most balanced plan
6. Output:
   - Plan for each driver (`results/planreport.txt`)
   - Total distance for each driver
   - Visual summary (`results/delivery_plan_visual.png`)

## Key Points
- Prioritizing urgent stops ensures the most important deliveries are done first
- Assigning longer stops first helps avoid one driver being overloaded
- The greedy approach is easy to scale
- Visual output makes it easy to spot imbalances
- This method can be extended for:
  - More drivers
  - Weighted priorities
  - Time-based constraints in future versions

## Output Example
```text
--- Priority Sorter (Best Balance) ---
Driver A: L4, L8, L2 → 21 km
Driver B: L1, L3, L5 → 20 km
Driver C: L7, L6, L9 → 23 km
Distance Gap: 3 km
Best plan (smallest distance gap)
```

---

## How to Run This Project

1. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Run the main program:**
   ```bash
   python src/deliverymanager.py
   ```

- Output files will be saved in the `results/` folder.
- You can change the input CSV in the `samples/` folder as needed.
