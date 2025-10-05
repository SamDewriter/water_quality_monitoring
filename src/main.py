import pandas as pd
from load_data import load_csv
from clean_data import clean_sensor_data
from evaluate import WaterQualityEvaluator

def main():
    # Get input from user
    file_path = input("Enter the path to your CSV file: ")
    location_name = input("Enter the location name (e.g., Lake A): ")
    
    # Load data
    print("Loading data...")
    df = load_csv(file_path)
    
    if df is None:
        print("Failed to load data. Exiting.")
        return
    
    print(f"Loaded {len(df)} rows of data")
    
    # Clean data
    print("Cleaning data...")
    cleaned_df = clean_sensor_data(df)
    
    # Evaluate data
    print("Evaluating water safety...")
    evaluator = WaterQualityEvaluator()
    results = evaluator.evaluate_dataframe(cleaned_df, location_name)
    
    # Print results
    print("\n--- Water Safety Results ---")
    for result in results:
        print(result)

    # Bonus: Count safe vs unsafe
    safe_count = sum(1 for result in results if "✅ Safe" in result)
    unsafe_count = len(results) - safe_count
    
    print(f"\nSummary: {safe_count} safe, {unsafe_count} unsafe")
    
    # Bonus: Save to CSV
    results_df = pd.DataFrame({
        'sensor_id': cleaned_df['sensor_id'],
        'result': [r.split(': ')[1] for r in results]
    })
    results_df.to_csv('results.csv', index=False)
    print("Results saved to results.csv")


main()