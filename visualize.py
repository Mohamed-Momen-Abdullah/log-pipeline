import pandas as pd
import matplotlib.pyplot as plt
import os

def main():
    # Ensure the images directory exists
    os.makedirs("images", exist_ok=True)

    # Read the processed data
    try:
        pdf = pd.read_csv("log_counts.csv")
    except FileNotFoundError:
        print("Error: log_counts.csv not found. Please run process.py first.")
        return

    # Generate the bar chart
    plt.figure(figsize=(8, 5))
    plt.bar(pdf["level"], pdf["count"])
    
    # Format the chart
    plt.title("Log Levels Distribution")
    plt.xlabel("Log Level")
    plt.ylabel("Count")

    # Save the output image instead of just showing it in a popup window
    output_path = "images/bar_chart.png"
    plt.savefig(output_path)
    print(f"Visualization successfully saved to {output_path}")

if __name__ == "__main__":
    main()
