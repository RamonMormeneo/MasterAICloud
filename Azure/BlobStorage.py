#CRUD

# primero importamos la string de conexión

import os                           # libreria del sistema operativo
from dotenv import load_dotenv      # carga variables de entorno 


load_dotenv()

AZURE_BLOB_STRING = os.getenv('AZURE_BLOB_STRING')

# importamos e iniciamos el cliente de conexión

from azure.storage.blob import BlobServiceClient


cliente = BlobServiceClient.from_connection_string(AZURE_BLOB_STRING)

# definimos el nombre del contenedor

CONTENEDOR = 'test'

def create_blob(blob: str, data: str) -> None:
    """
    Función para crear un contenedor y subir un blob al contenedor.
    
    Params:
    blob: string con el nombre del blob
    data: string con los datos a escribir
    """
    
    global cliente, CONTENEDOR
    
    try:
        # cliente para el contenedor
        contenedor = cliente.get_container_client(CONTENEDOR)
        
        
        # crear el contenedor si no existe
        if not contenedor.exists():
            contenedor.create_container()
            print(f'Contenedor "{CONTENEDOR}" creado.')
            
            
        # subir el blob, si no existe lo crea, ademása si existe se sobreescribe
        cliente_blob = contenedor.get_blob_client(blob)
        
        cliente_blob.upload_blob(data, overwrite=True)
        
        print(f'Blob "{blob}" creado correctamente.')
    
    # si surge un error se hace el print
    except Exception as e:
        print(f'Error al crear el blob: {e}')

# nombre archivo y datos

nombre_blob = 'prueba.txt'

datos = 'Hola, este es un ejemplo de Azure Blob Storage.'

create_blob(nombre_blob, datos)

def upload_file_to_blob(blob: str, ruta: str) -> None:
    """
    Sube un archivo local a Azure Blob Storage.
    
    Params:
    blob: string con el nombre del blob, nombre del archivo en Azure
    ruta: string con la ruta al archivo que subimos
    """
    
    global cliente, CONTENEDOR
    
    
    try:
        # cliente para el contenedor
        contenedor = cliente.get_container_client(CONTENEDOR)

        # crear el contenedor si no existe
        if not contenedor.exists():
            contenedor.create_container()
            print(f'Contenedor "{CONTENEDOR}" creado.')
            

        # cliente para el blob
        cliente_blob = contenedor.get_blob_client(blob)

        # leer el archivo y subirlo al blob, sobreescribe si existe
        with open(ruta, 'rb') as f:
            cliente_blob.upload_blob(f, overwrite=True)
            
            print(f'Archivo "{ruta}" subido al blob "{blob}" en el contenedor "{CONTENEDOR}".')
    
    
    # si surge un error se hace el print
    except Exception as e:
        print(f'Error al subir el archivo al blob: {e}')

# nombre blob y ruta

nombre_blob = 'prueba2.txt'

ruta = 'prueba2.txt'

upload_file_to_blob(nombre_blob, ruta)

def read_blob(blob: str) -> str:
    """
    Leer el contenido de un blob.
    
    Params:
    blob: string con el nombre del blob, nombre del archivo en Azure
    
    Returns:
    string con el contenido del archivo txt (como ejemplo)
    """
    
    global cliente, CONTENEDOR
    
    
    try:
        # cliente del blob
        cliente_blob = cliente.get_blob_client(container=CONTENEDOR, blob=blob)
        
        # descargar contenido
        data = cliente_blob.download_blob().readall()

        return data.decode('utf-8')
    
    
    # si surge un error se hace el print
    except Exception as e:
        print(f'Error al leer el blob: {e}')
        
    
# test 1

read_blob('prueba.txt')

# test 2

read_blob('prueba2.txt')

def update_blob(blob: str, datos: str) -> None:
    """
    Actualizar el contenido de un blob, se sobrescribe con la función create_blob.
    
    Params:
    blob: string con el nombre del blob
    data: string con los datos a sobreescribir
    """
    
    global create_blob
    
    
    try:
        create_blob(blob, datos)
        print(f'Blob "{blob}" actualizado correctamente.')
        
        
    except Exception as e:
        print(f'Error al actualizar el blob: {e}')


# nombre archivo y datos

nombre_blob = 'prueba.txt'

datos = 'Ahora, este archivo ha sido actualizado en Azure.'

update_blob(nombre_blob, datos)

read_blob(nombre_blob)

def delete_blob(blob: str) -> None:
    """
    Eliminar un blob del contenedor.
    
    Params:
    blob: string con el nombre del blob
    """
    
    global cliente, CONTENEDOR
    
    try:
        cliente_blob = cliente.get_blob_client(container=CONTENEDOR, blob=blob)
        cliente_blob.delete_blob()
        print(f'Blob "{blob}" eliminado correctamente.')
        
        
    except Exception as e:
        print(f'Error al eliminar el blob: {e}')

nombre_blob = 'prueba.txt'

delete_blob(nombre_blob)