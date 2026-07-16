#!/bin/bash

echo "🚀 Starting Data Processing Pipeline..."

# 1. Run the PySpark ETL job
echo "⏳ Extracting and transforming logs via PySpark..."
spark-submit process.py

# 2. Run the visualization script
echo "📊 Generating Matplotlib visualizations..."
python3 visualize.py

echo "✅ Pipeline execution finished successfully!"
