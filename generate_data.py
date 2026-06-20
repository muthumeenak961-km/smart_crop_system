import random
import pandas as pd

rows = []

soil_types = ["Clay", "Sandy", "Loamy"]
crops = ["Rice", "Wheat", "Maize", "Barley"]

for i in range(1000):
    rows.append([
        random.randint(20,35),
        random.randint(50,90),
        random.randint(100,250),
        round(random.uniform(5.5,7.5),1),
        random.randint(30,70),
        random.randint(40,80),
        random.randint(35,75),
        random.choice(soil_types),
        random.choice(crops)
    ])

df = pd.DataFrame(rows, columns=[
    "Temperature","Humidity","Rainfall","Soil_pH",
    "Nitrogen","Phosphorus","Potassium","Soil_Type","Crop"
])

df.to_csv("crop_data.csv", index=False)
print("✅ Dataset generated")