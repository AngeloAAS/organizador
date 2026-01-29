import os
from pathlib import Path

# Configuración de rutas
carpeta_objetivo = Path.home() / "Downloads"

categorias = {
    "Imagenes": [".png", ".jpg", ".jpeg", ".gif"],
    "Documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".avi", ".mkv"],
    "Musica": [".mp3", ".wav"],
}

# 1. Invertimos el diccionario para búsqueda rápida
extension_a_categoria = {}
for categoria, exts in categorias.items():
    for ext in exts:
        extension_a_categoria[ext.lower()] = categoria

# 2. Obtenemos la lista real de archivos dentro de la carpeta
archivos = [f for f in carpeta_objetivo.iterdir() if f.is_file()]

# 3. Iteramos sobre esa lista de archivos
for archivo in archivos:
    ext = archivo.suffix.lower()
    
    # Buscamos la categoría o asignamos "Otros"
    categoria_destino = extension_a_categoria.get(ext, "Otros")
    
    # Creamos la ruta completa de destino
    destino_dir = carpeta_objetivo / categoria_destino
    
    # Creamos la carpeta si no existe
    destino_dir.mkdir(exist_ok=True)
    
    # Movemos el archivo
    archivo.rename(destino_dir / archivo.name)
    print(f"Movido {archivo.name} a {categoria_destino}/")