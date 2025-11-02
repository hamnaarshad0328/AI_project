import matplotlib.pyplot as plt
import pandas as pd

# Load the data
data = pd.read_csv("results.csv")

# Extract epochs and metrics
epochs = data["epoch"]
mAP50_95 = data["metrics/mAP50-95(B)"]
recall = data["metrics/recall(B)"]
precision = data["metrics/precision(B)"]
mAP50 = data["metrics/mAP50(B)"]

# Create the plot with two y-axes
fig, ax1 = plt.subplots(figsize=(10, 6))

# Plot mAP50-95 on the primary y-axis
ax1.plot(epochs, mAP50_95, label='mAP50-95', color='blue')
ax1.set_xlabel('Epoch')
ax1.set_ylabel('mAP50-95', color='blue')
ax1.tick_params(axis='y', labelcolor='blue')
ax1.grid(True)

# Create a secondary y-axis for Recall, Precision, and mAP50
ax2 = ax1.twinx()
ax2.plot(epochs, recall, label='Recall', color='green')
ax2.plot(epochs, precision, label='Precision', color='red')
ax2.plot(epochs, mAP50, label='mAP50', color='orange')
ax2.set_ylabel('Recall / Precision / mAP50', color='black')
ax2.tick_params(axis='y', labelcolor='black')

# Set y-axis limits to better show fluctuations
ax1.set_ylim(0.70, 1.0)  # For mAP50-95
ax2.set_ylim(0.93, 1.0)  # For Recall, Precision, mAP50 to match individual graph scales

# Add title and legend
plt.title('Validation Metrics Over Epochs')
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='lower right')

# Save the plot
plt.savefig('validation_metrics_updated.png')