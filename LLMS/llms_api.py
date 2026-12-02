from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()
# object delartion 
llm=ChatOpenAI(model="gpt-4")

# invole means starting ys input gviing to the llm 
result=llm.invoke("What is the whther today",maximumtoken_creation=256,temperature=0.2)

print(result.content)