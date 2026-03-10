import json
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


# Функция для извлечения ключевых метрик из Artillery JSON
def extract_metrics(filename):
    with open(filename, 'r') as f:
        data = json.load(f)

    # Artillery обычно хранит в summary → latencies
    latencies = data.get('aggregate', {}).get('latencies', {})

    if not latencies:
        # Если структура другая (иногда в histograms или summary)
        latencies = data.get('summary', {}).get('http.response_time', {})

    return {
        'Mean': latencies.get('mean', 0),
        'Median': latencies.get('median', 0),
        'p95': latencies.get('p95', 0),
        'p99': latencies.get('p99', 0),
        'Throughput': data.get('aggregate', {}).get('throughput', {}).get('meanRate', 0) * 60  # req/s → approx
    }


# Загружаем данные
memory_metrics = extract_metrics('results-memory.json')
mongo_metrics = extract_metrics('results-mongo.json')

# Создаём DataFrame для удобства
metrics = ['Mean', 'Median', 'p95', 'p99']
df = pd.DataFrame({
    'In-memory': [memory_metrics[m] for m in metrics],
    'MongoDB': [mongo_metrics[m] for m in metrics]
}, index=metrics)

print("Таблица метрик:")
print(df)

# Строим график
fig, ax = plt.subplots(figsize=(10, 6))
df.plot(kind='bar', ax=ax, rot=0, width=0.8)

ax.set_title('Сравнение задержек (latency) для In-memory и MongoDB\n(10 req/s, 60 секунд, 600 запросов)')
ax.set_ylabel('Latency, ms')
ax.set_xlabel('Перцентили и средние значения')
ax.grid(True, axis='y', linestyle='--', alpha=0.7)
ax.legend(title='База данных')

plt.tight_layout()
plt.savefig('latency_comparison.png', dpi=300)  # сохранит картинку в папку
plt.show()