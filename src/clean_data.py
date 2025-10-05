import pandas as pd
def clean_sensor_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean sensor data by handling missing or invalid values.
    
    Returns:
        pd.DataFrame: Cleaned data.
    """
    cleaned_df = df.copy()
    
    #Handle missing values - replace with None
    cleaned_df = cleaned_df.replace(['', 'NULL', 'null', 'NAN'], None)

    #Convert numeric columns
    numeric_columns = ['pH', 'turbidity', 'temperature', 'dissolved_oxygen']
    for col in numeric_columns:
        cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')
    
    return cleaned_df
