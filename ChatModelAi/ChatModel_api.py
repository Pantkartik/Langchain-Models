# using chatmodel instead of the legacy llms

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()

# object declaration for chatmodel
model=ChatOpenAI(model='gpt-4')
result=model.invoke("What is 2+2")
print(result.content)