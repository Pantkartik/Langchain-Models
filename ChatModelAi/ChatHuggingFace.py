from langchain_huggingface.chat_models import huggingface
from langchain_huggingface import ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

model=ChatHuggingFace(model="",temperature=0.1,maximum_completion_tokens=256)
result=model.invoke("what is the capital of india")

print(result.content)