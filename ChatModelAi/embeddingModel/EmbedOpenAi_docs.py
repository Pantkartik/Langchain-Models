#  for vector generation of docs consisting of large data

from scipy.stats import mode
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding=OpenAIEmbeddings(model="xxx",dimensions=32)
document=[
    "Delhi is the capital of india",
    "Paris is the capital of france",
    "I am learning model/embedding models"
]


result=embedding.embed_documents(document)

print(str(result))