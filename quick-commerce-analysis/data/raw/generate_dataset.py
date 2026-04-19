import pandas as pd
import numpy as np

def generate_dataset(n, output_path="data/raw/quick_commerce_dataset.csv"):

    df = pd.DataFrame({
        "order_id": ["ORD" + str(1000+i) for i in range(n)],
        "customer_id": ["CUST" + str(np.random.randint(500,1000)) for _ in range(n)],
        "distance_km": np.round(np.random.uniform(1, 10, n), 2),
        "order_value": np.random.randint(100, 2000, n),
        "city": np.random.choice(
            ["Mumbai","Delhi","Bangalore","Pune","Hyderabad","Nagpur","Navi Mumbai","Jaipur"], n
        ),
        "delivery_partner": np.random.choice(["Bike","Scooter"], n),
        "payment_method": np.random.choice(["UPI","COD","Card"], n),
        "product_category": np.random.choice(
            ["Grocery","Snacks","Dairy","Beverages","Electronics"], n
        ),
        "weather": np.random.choice(["Clear","Rainy","Cloudy","Foggy"], n),
        "traffic_level": np.random.choice(["Low","Medium","High"], n),
        "order_volume": np.random.randint(1, 5, n)
    })

    # Only basic time
    df['order_time'] = pd.date_range(start='2024-01-01', periods=n, freq='min')

    df.to_csv(output_path, index=False)

    print("Raw dataset created ✅")

    return df

#generate_dataset()