import os

from clean_data import clean_sensor_data
from evaluate import WaterQualityEvaluator
from load_data import load_csv

INPUT_PATH = "data/sensor_data.csv"
OUTPUT_PATH = "results/results.csv"
ROWS_TO_SHOW = 5


def main() -> None:
    data = load_csv(INPUT_PATH)
    cleaned = clean_sensor_data(data)

    evaluator = WaterQualityEvaluator()
    evaluated = evaluator.evaluate(cleaned)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    evaluated.to_csv(OUTPUT_PATH, index=False)

    rows_to_show = evaluated.head(ROWS_TO_SHOW)
    for _, row in rows_to_show.iterrows():
        sensor = row.get("sensor_id", "Unknown sensor")
        timestamp = row.get("timestamp", "Unknown time")
        status = "✅ Safe" if row.get("is_safe") else "❌ Unsafe"
        if status.startswith("❌") and row.get("issues"):
            status = f"{status} ({row['issues']})"
        print(f"Sensor {sensor} at {timestamp}: {status}")

    total = len(evaluated)
    safe = int(evaluated["is_safe"].sum())
    unsafe = total - safe
    print("\nSummary:")
    print(f"  Total readings analysed: {total}")
    print(f"  Safe readings:   {safe}")
    print(f"  Unsafe readings: {unsafe}")
    print(f"\nResults saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
