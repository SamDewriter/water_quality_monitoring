import pandas as pd
class WaterQualityEvaluator:
    def __init__(self, ph_range=(6.5, 8.5), turbidity_threshold=1.0):
        self.ph_range = ph_range
        self.turbidity_threshold = turbidity_threshold

    def is_safe(self, row: pd.Series, location_name) -> bool:
        """
        Determine if a row of water data is safe.
        """
        sensor_id = row['sensor_id']
        ph = row['pH']
        turbidity = row['turbidity']

        #check for missing values
        if pd.isna(ph):
            return f"Sensor {sensor_id} at {location_name}: ❌ Unsafe (missing pH)"
        if pd.isna(turbidity):
            return f"Sensor {sensor_id} at {location_name}: ❌ Unsafe (missing turbidity)"
        
        #check ph range
        min_ph, max_ph = self.ph_range
        if ph < min_ph:
            return f"Sensor {sensor_id} at {location_name}: ❌ Unsafe (pH too low)"
        elif ph > max_ph:
            return f"Sensor {sensor_id} at {location_name}: ❌ Unsafe (pH too high)"
        
        # Check turbidity
        if turbidity > self.turbidity_threshold:
            return f"Sensor {sensor_id} at {location_name}: ❌ Unsafe (turbidity too high)"
        
        # If all checks pass
        return f"Sensor {sensor_id} at {location_name}: ✅ Safe"
    
    def evaluate_dataframe(self, df, location_name):
        """
        Evaluate all rows in the dataframe
        """
        results = []
        for index, row in df.iterrows():
            result = self.is_safe(row, location_name)
            results.append(result)
        return results