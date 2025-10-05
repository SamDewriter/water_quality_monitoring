import pandas as pd

class WaterQualityEvaluator:
    def __init__(self, ph_range=(6.5, 8.5), turbidity_threshold=1.0):
        self.ph_range = ph_range
        self.turbidity_threshold = turbidity_threshold

    def is_safe(self, row: pd.Series) -> bool:
        """
        Determine if a row of water data is safe.
        """
        ph_min, ph_max = self.ph_range
        ph_value = row.get("pH")
        turbidity_value = row.get("turbidity")

        if pd.isna(ph_value) or pd.isna(turbidity_value):
            return False
        if not (ph_min <= ph_value <= ph_max):
            return False
        if turbidity_value > self.turbidity_threshold:
            return False
        return True
