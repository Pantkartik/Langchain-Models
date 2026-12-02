from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv
load_dotenv()

embedding=OpenAIEmbeddings(model="xxx",dimensions=32)

result=embedding.embed_query("What is the age of kartik pant")

print(str(result))