
# STEP 1: IMPORT LIBRARIES

import pandas as pd
import numpy as np


# STEP 2: SET RANDOM SEED

np.random.seed(42)


# STEP 3: GENERATE 300 STUDENTS

reg_days_before = np.random.randint(0, 31, 300)

hostel_distance_km = np.random.uniform(0.5, 15, 300)


# STEP 4: GENERATE ATTENDANCE

attended = []

for distance in hostel_distance_km:

    if distance <= 6:

        attendance = np.random.choice(
            [1, 0],
            p=[0.70, 0.30]
        )

    else:

        attendance = np.random.choice(
            [1, 0],
            p=[0.25, 0.75]
        )

    attended.append(attendance)


# STEP 5: CREATE DATAFRAME

df = pd.DataFrame({

    "reg_days_before": reg_days_before,

    "hostel_distance_km": hostel_distance_km,

    "attended": attended

})


# STEP 6: DISPLAY DATA

print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nAttendance Counts:")
print(df["attended"].value_counts())


# STEP 7: SAVE CSV FILE

df.to_csv("fest_registrations.csv", index=False)

print("\nCSV file saved successfully!")
