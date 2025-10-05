import pandas as pd


def clean_sensor_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean sensor data by handling missing or invalid values.

    Returns:
        pd.DataFrame: Cleaned data.
    """

    cleaned = df.copy()

    # Remove duplicate rows that may come from repeated exports.
    cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    text_columns = cleaned.select_dtypes(include="object").columns
    cleaned[text_columns] = cleaned[text_columns].apply(lambda col: col.str.strip())

    # Make sure numeric columns are floats so we can compare them.
    numeric_columns = ["pH", "turbidity", "dissolved_oxygen", "temperature"]
    for column in numeric_columns:
        if column in cleaned.columns:
            cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    return cleaned
