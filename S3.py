
#necesario install boto3 botocore
#crud

# primero importamos la secret key y la key id

import os                           # libreria del sistema operativo
from dotenv import load_dotenv      # carga variables de entorno 


load_dotenv()

AWS_SECRET_KEY_S3 = os.getenv('AWS_SECRET_KEY_S3')
AWS_KEY_ID = os.getenv('AWS_KEY_ID')

# importamos boto

import boto3
from botocore.client import Config

# iniciamos el cliente

cliente = boto3.client('s3',
                       aws_access_key_id=AWS_KEY_ID,
                       aws_secret_access_key=AWS_SECRET_KEY_S3,
                       region_name='eu-central-1',
                       endpoint_url='https://s3.eu-central-1.amazonaws.com',
                       config=Config(signature_version='s3v4'))

# nombre del bucket

BUCKET = 'yonaejemplo'

cliente.upload_file(Bucket=BUCKET,            # nombre del bucket
                    Key='carpeta/prueba.txt', # ruta dentro del bucket 
                    Filename='prueba.txt'     # ruta al archivo local 
                   )

# lectura directa de archivo

s3 = boto3.resource('s3',
                    region_name='eu-central-1', 
                    aws_access_key_id=AWS_KEY_ID, 
                    aws_secret_access_key=AWS_SECRET_KEY_S3)

archivo = s3.Object(bucket_name=BUCKET,
                    key='carpeta/prueba.txt')


archivo.get()['Body'].read()

# descarga

cliente.download_file(Bucket=BUCKET,            # nombre del bucket
                    Key='carpeta/prueba.txt',   # ruta dentro del bucket 
                    Filename='prueba.txt'       # ruta al archivo local 
                    )

archivos = [e['Key'] for e in cliente.list_objects(Bucket=BUCKET, 
                                                   Prefix='carpeta/prueba.txt')['Contents']]
        
archivos

for e in archivos:
    
    cliente.delete_object(Bucket=BUCKET, Key=e)

# comprobación

try:
    s3 = boto3.resource('s3',
                        region_name='eu-central-1', 
                        aws_access_key_id=AWS_KEY_ID, 
                        aws_secret_access_key=AWS_SECRET_KEY_S3)

    archivo = s3.Object(bucket_name=BUCKET,
                        key='carpeta/prueba.txt')


    archivo.get()['Body'].read()
    
except Exception as e:
    print(e)

#Resumen

class S3_AWS:

    def __init__(self, bucket):

        self.bucket = bucket
        self.region = 'eu-central-1'
        self.AWS_SECRET_KEY_S3 = AWS_SECRET_KEY_S3
        self.AWS_KEY_ID = AWS_KEY_ID

        self.cliente = boto3.client('s3',
                                    aws_access_key_id=self.AWS_KEY_ID,
                                    aws_secret_access_key=self.AWS_SECRET_KEY_S3,
                                    region_name=self.region,
                                    endpoint_url=f'https://s3.{self.region}.amazonaws.com',
                                    config=Config(signature_version='s3v4'))
        
        
        
    def subir_archivo(self, ruta_s3: str, ruta_local: str) -> None:
        
        print('Subiendo archivo...')
        
        self.cliente.upload_file(Bucket=self.bucket, 
                                 Key=ruta_s3,                     
                                 Filename=ruta_local)
        
        
        print('Archivo subido.')
        
    
    
    def leer_archivo(self, ruta_s3: str) -> str:
        
        s3 = boto3.resource('s3',
                            region_name=self.region, 
                            aws_access_key_id=self.AWS_KEY_ID, 
                            aws_secret_access_key=self.AWS_SECRET_KEY_S3)

        archivo = s3.Object(bucket_name=self.bucket,
                            key=ruta_s3)


        return archivo.get()['Body'].read()
        
      
    
    
    def descargar_archivo(self, ruta_s3: str, ruta_local: str) -> None:
        
        print('Descargando archivo...')
        
        self.cliente.download_file(Bucket=self.bucket, 
                                   Key=ruta_s3,                     
                                   Filename=ruta_local)
        
        
        print('Archivo descargado.')
        
        
    def borrar_archivo(self, ruta_s3: str):
        
        print('Borrando archivo...')
        
        archivos = [e['Key'] for e in cliente.list_objects(Bucket=self.bucket, 
                                                           Prefix=ruta_s3)['Contents']]
        
        for e in archivos:
            cliente.delete_object(Bucket=self.bucket, Key=e)
            
        print('Archivo borrado.')

ruta_local = 'prueba.txt'

ruta_s3 = 'carpeta/prueba.txt'

BUCKET

s3 = S3_AWS(BUCKET)

s3.subir_archivo(ruta_s3, ruta_local)

s3.leer_archivo(ruta_s3)

s3.descargar_archivo(ruta_s3, ruta_local)

s3.borrar_archivo(ruta_s3)