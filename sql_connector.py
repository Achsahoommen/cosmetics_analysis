import pandas as pd
from sqlalchemy import create_engine

import pandas as pd
from sqlalchemy import create_engine

# Load Excel first
df = pd.read_excel(
    r"C:\Users\achsa\OneDrive\Desktop\project\2026\project\datasets\cosmetics_cleaned.xlsx"
)

# Create connection
engine = create_engine(
    "mysql+pymysql://root:Achsah,2005@localhost/cosmeticdb"
)

# Export to MySQL
df.to_sql(
    "cosmetics_cleaned",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data imported successfully!")