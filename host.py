from http.server import HTTPServer, SimpleHTTPRequestHandler
import os
import sys
import shutil

def run_server(archivo_path, port=6742):
    # Crear directorio temporal para servir el archivo
    temp_dir = 'temp_share'
    os.makedirs(temp_dir, exist_ok=True)
    
    # Copiar el archivo al directorio temporal
    nombre_archivo = os.path.basename(archivo_path)
    shutil.copy2(archivo_path, os.path.join(temp_dir, nombre_archivo))
    
    # Cambiar al directorio temporal
    os.chdir(temp_dir)
    
    # Obtener la IP local
    import socket
    hostname = socket.gethostname()
    local_ip = socket.gethostbyname(hostname)
    
    print(f"Compartiendo archivo: {nombre_archivo}")
    print(f"Servidor iniciado en:")
    print(f"- Local: http://localhost:{port}/{nombre_archivo}")
    print(f"- Red local: http://{local_ip}:{port}/{nombre_archivo}")
    
    # Iniciar el servidor
    try:
        server_address = ('', port)
        httpd = HTTPServer(server_address, SimpleHTTPRequestHandler)
        
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nServidor detenido.")
        httpd.server_close()
        # Limpiar directorio temporal
        os.chdir('..')
        shutil.rmtree(temp_dir)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        print("Uso: python host.py <ruta_del_archivo>")
        sys.exit(1)
    
    archivo_path = sys.argv[1]
    if not os.path.exists(archivo_path):
        print(f"Error: El archivo {archivo_path} no existe")
        sys.exit(1)
        
    run_server(archivo_path)
