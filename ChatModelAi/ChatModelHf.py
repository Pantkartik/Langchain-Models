# import from hugging face
from tiktoken import model
from langchain_huggingface import ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

# this model is run in local machine

llm=ChatHuggingFace(
    repo_id="",
    task="text-generation",
    pipeline_kwargs={"max_new_tokens":256,
    "temperature":0.1,
    "do_sample":True}
    )
    
model=ChatHuggingFace(llm=llm)
result=model.invoke("What is the capital of india")

print(result.content)