# benchmark.ipynb
import matplotlib.pyplot as plt
import pandas as pd
import requests, time, random

# 1. Lambda (Batch + Streaming)
def lambda_batch(file):
    start = time.time()
    df = pd.read_csv(file)
    avg = df["valor"].mean()
    end = time.time()
    return avg, end - start

def lambda_streaming(n=1000):
    start = time.time()
    result = []
    for _ in range(n):
        result.append(random.randint(1,100) * 2)
        time.sleep(0.001)
    end = time.time()
    return len(result), end - start

# 2. Kappa (solo streaming)
def kappa_streaming(n=1000):
    start = time.time()
    result = []
    for _ in range(n):
        result.append(random.randint(1,100)**2)
        time.sleep(0.001)
    end = time.time()
    return len(result), end - start

# 3. API Local (FastAPI)
def api_local(n=100):
    url = "http://127.0.0.1:8000/ingesta/"
    tiempos = []
    for i in range(n):
        start = time.time()
        requests.post(url, json={"id": i, "valor": random.randint(1,100)})
        end = time.time()
        tiempos.append(end - start)
    return n, sum(tiempos)/len(tiempos)

# 4. API Externa (Alpha Vantage)
def api_alpha(symbol="MSFT", n=5):
    API_KEY = "demo"   
    url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=1min&apikey={API_KEY}"

    tiempos = []
    for _ in range(n):
        start = time.time()
        r = requests.get(url)
        end = time.time()
        tiempos.append(end - start)
    return n, sum(tiempos)/len(tiempos)

# Benchmark
file = "C:/Users/Zenbook/OneDrive/Escritorio/MAESTRÍA/II SEMESTRE/INTELIGENCIA DE NEGOCIOS Y ANALÍTICA DE DATOS/dataset.csv"

# Lambda
avg, t_batch = lambda_batch(file)
_, t_stream_lambda = lambda_streaming(1000)

# Kappa
_, t_kappa = kappa_streaming(1000)

# API Externa (Alpha Vantage)
_, t_api_alpha = api_alpha("MSFT", n=5)


# Resultados
resultados = {
    "Lambda (Batch)": t_batch,
    "Lambda (Streaming)": t_stream_lambda,
    "Kappa": t_kappa,
    "API Externa": t_api_alpha
}

print("Resultados (segundos):")
for k,v in resultados.items():
    print(f"{k}: {v:.4f} s")

# Gráfico comparativo
arquitecturas = list(resultados.keys())
tiempos = list(resultados.values())

plt.figure(figsize=(8,5))
plt.bar(arquitecturas, tiempos, color="skyblue")
plt.ylabel("Segundos")
plt.title("Comparación de Latencia entre Arquitecturas")
plt.xticks(rotation=20)
plt.show()


'''#este es con el demo de alphavantage
import requests
import time

API_KEY = "demo"
symbol = "MSFT"

url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=1min&apikey={API_KEY}"

start = time.time()
response = requests.get(url)
end = time.time()

data = response.json()

print("Tiempo de respuesta:", round(end - start, 4), "s")
print("Ejemplo de datos recibidos:")
print(list(data.keys()))

import requests
import time

API_KEY = "demo"
symbol = "AAPL"
url = f"https://www.alphavantage.co/query?function=TIME_SERIES_INTRADAY&symbol={symbol}&interval=1min&apikey={API_KEY}"

# Realizar 5 consultas y medir tiempo
tiempos = []
for i in range(5):
    start = time.time()
    r = requests.get(url)
    end = time.time()
    tiempos.append(end - start)

print("Latencias individuales:", [round(t, 4) for t in tiempos])
print("Latencia promedio:", round(sum(tiempos)/len(tiempos), 4), "s")

'''
#esto es generando mi propio dataset
'''
# lambda_batch_streaming.py
import pandas as pd
import numpy as np
import time
import random

# Generar dataset con 100,000 filas
n = 100000
data = {
    "id": range(1, n+1),
    "valor": np.random.randint(1, 1000, n)
}

df = pd.DataFrame(data)

# Guardar como CSV
df.to_csv("dataset.csv", index=False)
print("Dataset creado: dataset.csv")

# --- Batch Layer ---
def batch_processing(file):
    start = time.time()
    df = pd.read_csv(file)
    # ejemplo: calcular promedio de una columna
    avg = df["valor"].mean()
    end = time.time()
    return avg, end - start

# --- Streaming Layer (simulada con un bucle) ---
def streaming_processing(data):
    start = time.time()
    result = []
    for d in data:
        # procesar dato en tiempo real
        result.append(d * 2)
        time.sleep(0.001)  # simula delay de llegada
    end = time.time()
    return result, end - start

if __name__ == "__main__":
    # Dataset simulado
    file = "C:/Users/Zenbook/OneDrive/Escritorio/MAESTRÍA/II SEMESTRE/INTELIGENCIA DE NEGOCIOS Y ANALÍTICA DE DATOS/dataset.csv"
    avg, t_batch = batch_processing(file)
    print(f"Batch -> promedio: {avg}, tiempo: {t_batch:.4f}s")

    data = [random.randint(1,100) for _ in range(1000)]
    result, t_stream = streaming_processing(data)
    print(f"Streaming -> {len(result)} registros, tiempo: {t_stream:.4f}s")
'''
