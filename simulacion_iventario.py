from datetime import datetime, timedelta
import random
import pandas as pd # Lo usaremos al final solo para guardar el CSV/JSON fácil

def simular_inventario(numero_registros):
    # --- datos---
    nombres_base = ["Laptop", "Monitor", "Teclado", "Mouse", "Impresora", "Scanner"]
    categorias = [1, 2, 3, 4, 5] # id_categoria (PK de tu tabla CATEGORIA)
    almacenes = [101, 102, 103]   # id_almacen (PK de tu tabla ALMACEN)
    
    fecha_inicial = datetime(2023, 1, 1)
    productos = []

    for i in range(numero_registros):
        # Generar fecha aleatoria
        fecha_simulada = fecha_inicial + timedelta(days=random.randint(0, 365))
        
        # --- INYECCIÓN DE ERRORES ---
        # 1. Simular nulos: El 5% de las veces el precio será None
        precio_azar = random.randint(50000, 500000)
        if random.random() < 0.05: 
            precio_azar = None
            
        # 2. Simular nombres con ruido (espacios o minúsculas)
        nombre_sucio = random.choice(nombres_base)
        if i % 10 == 0: # Cada 10 registros, ensuciamos el nombre
            nombre_sucio = f"  {nombre_sucio.lower()}  "

        # --- ESTRUCTURA ---
        producto = {
            "id_productos": i + 1,
            "id_categoria": random.choice(categorias),
            "id_almacen": random.choice(almacenes),
            "nombre": nombre_sucio,
            "precio_compra": precio_azar,
            "precio_actual": random.randint(60000, 700000),
            "stock_actual": random.randint(0, 100),
            "fecha_registro": fecha_simulada.strftime("%Y-%m-%d")
        }
        
        productos.append(producto)
        
        # 3. Simular Duplicados: Cada 20 registros, repetimos el anterior
        if i % 20 == 0 and i > 0:
            productos.append(producto.copy())

    return productos

# --- EJECUCIÓN Y EXPORTACIÓN ---
datos_simulados = simular_inventario(1000)

# Convertimos a DataFrame  (Exportar a CSV y JSON)
df = pd.DataFrame(datos_simulados)

df.to_csv("inventario_proyecto.csv", index=False)
df.to_json("inventario_proyecto.json", orient="records", indent=4)

print(f" Se han generado {len(df)} registros (incluyendo duplicados e inyección de errores).")
print(df.head(10))