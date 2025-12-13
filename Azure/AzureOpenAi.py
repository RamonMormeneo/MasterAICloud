import os
from dotenv import load_dotenv

load_dotenv()

# endpoint y api key

AZURE_OPENAI_ENDPOINT = os.getenv('AZURE_OPENAI_ENDPOINT')

AZURE_OPENAI_API_KEY = os.getenv('AZURE_OPENAI_API_KEY')

from langchain_openai import AzureChatOpenAI

llm = AzureChatOpenAI(deployment_name='gpt-4o', temperature=0.7)

respuesta = llm.invoke('Dime los principales emperadores romanos.').content

print(respuesta)