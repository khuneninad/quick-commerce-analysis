import numpy as np
import pandas as pd
import uuid

def add_features(df):

    # Ensure datetime
    df['order_time'] = pd.to_datetime(df['order_time'])

    # 🚚 Delivery Time
    df['delivery_time'] = df['order_time'] + pd.to_timedelta(
        df['distance_km'] * 5 + np.random.randint(5, 20, len(df)),
        unit='m'
    )
    # Fix Order_ID
    df['order_id'] = [str(uuid.uuid4())[:8] for _ in range(len(df))]

    # ⏱ Delivery Duration
    df['delivery_time_minutes'] = (
        df['delivery_time'] - df['order_time']
    ).dt.total_seconds() / 60

    # 🚦 Peak Hour
    df['is_peak_hour'] = df['order_time'].dt.hour.isin([18,19,20]).astype(int)

    # 🔁 Customer Retention
    df['customer_retention_flag'] = df.duplicated('customer_id').astype(int)

    # 🚨 Delivery Status
    base_condition = (
        (df['distance_km'] > 5) |
        (df['traffic_level'] == 'High') |
        (df['weather'] == 'Rainy')
    )

    random_flip = np.random.rand(len(df)) < 0.2

    df['delivery_status'] = (base_condition ^ random_flip).map({
        True: 'Late',
        False: 'On Time'
    })
    print("Features added ✅")
    return df
    
