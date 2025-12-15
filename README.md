# UpCurl - Servidor HTTP para compartir archivos

Un servidor HTTP simple escrito en Python para compartir archivos en tu red local.

## ¿Cómo funciona?

Este script crea un servidor HTTP temporal que sirve un archivo específico en tu red local.

## Uso

```bash
python host.py <ruta_del_archivo>
```

### Ejemplo

```bash
python host.py /path/to/tu/archivo.pdf
```

El servidor se iniciará en el puerto 6742 y te dará dos URLs:
- Local: `http://localhost:6742/nombre_archivo`
- Red local: `http://[tu_ip]:6742/nombre_archivo`

## Características

- ✅ Servidor HTTP simple y ligero
- ✅ Comparte archivos en tu red local
- ✅ Limpieza automática al detener el servidor
- ✅ Muestra tu IP local automáticamente
- ✅ Manejo de interrupciones (Ctrl+C)

## Requisitos

- Python 3.x
- Módulos estándar: `http.server`, `os`, `sys`, `shutil`, `socket`

## Instalación

No requiere instalación, solo descarga el script y ejecútalo.

## Detener el servidor

Presiona `Ctrl+C` en la terminal donde se está ejecutando el servidor.

## Nota

El servidor crea un directorio temporal `temp_share` que se elimina automáticamente al detener el servidor.