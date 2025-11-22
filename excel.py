import pandas as pd
import random
from datetime import datetime, timedelta

# Random seed
random.seed(42)

# Fake master data
projects = [f"PJT-{i:03d}" for i in range(1, 101)]
locations = ["Muscat", "Sohar", "Salalah", "Duqm"]
managers = ["Ahmed", "Ravi", "Kumar", "Ali", "Hassan"]
roles = ["Supervisor", "Worker", "Operator"]
workers = ["Arun", "Bilal", "Rahul", "Sadiq", "Joseph", "Faisal"]

data = []

for i in range(100):
    project_id = random.choice(projects)
    location = random.choice(locations)
    manager = random.choice(managers)
    worker = random.choice(workers)
    role = random.choice(roles)

    daily_wage = random.randint(8, 20)  # OMR
    material_cost = random.randint(100, 500)
    fuel_cost = random.randint(20, 100)
    machine_hours = random.randint(3, 12)

    units_produced = random.randint(20, 150)
    units_rejected = random.randint(0, 15)

    start_date = datetime.now() - timedelta(days=random.randint(15, 60))
    delivery_date = start_date + timedelta(days=random.randint(5, 20))

    status = "On Time" if (delivery_date - start_date).days <= 12 else "Delayed"

    data.append([
        project_id,
        location,
        manager,
        worker,
        role,
        daily_wage,
        material_cost,
        fuel_cost,
        machine_hours,
        units_produced,
        units_rejected,
        start_date.date(),
        delivery_date.date(),
        status
    ])

# Column names
columns = [
    "Project_ID",
    "Site_Location",
    "Project_Manager",
    "Worker_Name",
    "Role",
    "Daily_Wage_OMR",
    "Material_Cost_OMR",
    "Fuel_Cost_OMR",
    "Machine_Hours",
    "Units_Produced",
    "Units_Rejected",
    "Start_Date",
    "Delivery_Date",
    "Status"
]

# Create DataFrame
df = pd.DataFrame(data, columns=columns)

# Save to CSV
df.to_csv("precast_operations_data.csv", index=False)

print("✅ Fake dataset generated: precast_operations_data.csv")
