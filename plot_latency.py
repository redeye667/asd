import matplotlib.pyplot as plt
import numpy as np

# Твои реальные данные (замени на точные из results-*.json)
metrics = ['Mean', 'Median', 'p95', 'p99']

memory_latency = [1.2, 1.0, 2.0, 2.0]   # из results-memory.json
mongo_latency  = [0.7, 1.0, 1.0, 1.0]   # из results-mongo.json

x = np.arange(len(metrics))  # позиции столбцов
width = 0.35  # ширина столбцов

fig, ax = plt.subplots(figsize=(10, 6))

ax.bar(x - width/2, memory_latency, width, label='In-Memory', color='blue')
ax.bar(x + width/2, mongo_latency, width, label='MongoDB', color='orange')

ax.set_xlabel('Latency Metrics')
ax.set_ylabel('Latency (ms)')
ax.set_title('Latency Comparison: In-Memory vs MongoDB (20 req/s, 1200 requests)')
ax.set_xticks(x)
ax.set_xticklabels(metrics)
ax.legend()
ax.grid(axis='y', linestyle='--', alpha=0.7)

plt.tight_layout()
plt.savefig('figure1_latency_comparison.png', dpi=300)
plt.show()

# Figure 2: Line chart тренд
plt.figure(figsize=(9, 6))
plt.plot(metrics, memory_latency, marker='o', label='In-Memory', color='blue')
plt.plot(metrics, mongo_latency, marker='o', label='MongoDB', color='orange')
plt.title('Latency Trends Across Metrics')
plt.xlabel('Metrics')
plt.ylabel('Latency (ms)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig('figure2_latency_trends.png', dpi=300)
plt.show()

# Figure 3: Только MongoDB (bar)
plt.figure(figsize=(8, 5))
plt.bar(metrics, mongo_latency, color='orange')
plt.title('MongoDB Latency Distribution Across Metrics')
plt.xlabel('Metric')
plt.ylabel('Latency (ms)')
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('figure3_mongodb_latency.png', dpi=300)
plt.show()