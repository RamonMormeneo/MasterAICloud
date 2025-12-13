# primero importamos la secret key y la key id

import os                           # libreria del sistema operativo
from dotenv import load_dotenv      # carga variables de entorno 


load_dotenv()

AWS_SECRET_KEY_S3 = os.getenv('AWS_SECRET_KEY_S3')
AWS_KEY_ID = os.getenv('AWS_KEY_ID')

# importamos librerias

import boto3
import json

# creamos cliente para Bedrock

bedrock = boto3.client('bedrock-runtime', 
                       region_name='eu-central-1',
                       aws_access_key_id=AWS_KEY_ID,
                       aws_secret_access_key=AWS_SECRET_KEY_S3)


# identificador del modelo

modelo = 'anthropic.claude-v2:1'

# definimos el prompt, debe empezar por Human: y acabar con Assistant:

prompt = 'Human: dame una lista de los principales emperadores romanos. Assistant:'

# cuerpo de la solicitud

solicitud = json.dumps({'prompt': prompt,
                        'max_tokens_to_sample': 500,
                        'temperature': 0.7})

# peticion a Bedrock

respuesta = bedrock.invoke_model(modelId=modelo,
                                 body=solicitud,
                                 contentType='application/json',
                                 accept='application/json')

# leer y decodificar la respuesta

resultado = json.loads(respuesta['body'].read())

print(resultado['completion'])

#bedrock + langchain

# importamos el objeto LLM

from langchain_aws import BedrockLLM

# definimos el LLM

llm = BedrockLLM(credentials_profile_name='bedrock-admin', 
                 client=bedrock,
                 model_id=modelo,
                 streaming=True)

# obtenemos respuesta

for chunk in llm.stream('dame una lista de los principales emperadores romanos'):
    
    print(chunk, end='', flush=True)