from datetime import datetime, timedelta
import random
import pandas as pd

def simular_productos(numero_de_registros):
    #Datos
    categorias = ["Electrónica", "Hogar", "Oficina", "Accesorios", "Software"]
    almacenes = ["Bodega Norte", "Bodega Sur", "Principal"]
    marcas = ["Tech", "Eco", "Pro", "Smart"]
    productos_base = ["Monitor", "Teclado", "Mouse", "Cable HDMI", "Laptop", "Silla"]

    fecha_inicial = datetime(2024, 1, 1)
    lista_productos = []

    for i in range(numero_de_registros):
        # Lógica de fechas 
        fecha_simulada = fecha_inicial + timedelta(days=random.randint(0, 365))
        
        # Lógica de precios
        p_compra = random.randint(100, 1000)
        p_actual = p_compra * random.uniform(1.2, 1.5)

        producto = {
            "id_productos": i + 1,
            "id_categoria": random.randint(1, 5), # PK de la tabla Categoria
            "id_almacen": random.randint(1, 3),   # PK de la tabla Almacen
            "nombre": f"{random.choice(productos_base)} {random.choice(marcas)}",
            "precio_compra": p_compra,
            "precio_actual": round(p_actual, 2),
            "stock_actual": random.randint(0, 100),
            "stock_minimo": random.randint(5, 10),
            "fecha_registro": fecha_simulada.strftime("%Y-%m-%d")
        }
        lista_productos.append(producto)
        
    return lista_productos

# Ejecución
if __name__ == "__main__":
    total = 1000
    datos = simular_productos(total)
    
    # Convertimos a DataFrame para exportar (HU 3)
    df = pd.DataFrame(datos)
    
    # Exportar a los formatos requeridos
    df.to_csv("productos.csv", index=False)
    df.to_json("productos.json", orient="records", indent=4)
    
    print(f"✅ Se han generado {total} registros en productos.csv y productos.json")