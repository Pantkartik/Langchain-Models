from langchain_huggingface import ChatHuggingFace
from dotenv import load_dotenv

load_dotenv()

model=ChatHuggingFace(model="qwen/qwen3.7-flash:free")
model_history=[]
while True:
    user_input=input("You: ")
    # initial history while input
    model_history.append(user_input)
    if user_input=="exit" or "EXIT":
        break

    response=model.invoke()

    # save the memory for the model
    model_history.append(response)
    print(response.content)