import pandas as pd


def load_csv(filepath: str) -> pd.DataFrame:
    """
    Load sensor data from a CSV file.

    Args:
        filepath (str): Path to the CSV file.

    Returns:
        pd.DataFrame: Loaded data as a pandas DataFrame.
    """

    return pd.read_csv(filepath, parse_dates=["timestamp"])
