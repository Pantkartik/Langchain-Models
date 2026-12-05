from langchain_huggingface import ChatHuggingFace
from dotenv import load_dotenv


load_dotenv()
# need to store the history for the ai memory 
model=ChatHuggingFace(model='qwen/qwen3.7-flash:free',max_tokens=1024)
chat_history=[]
while True:
    user_input=input("You : ")
    # append the initial input of the user
    chat_history.append(user_input)
    if user_input == "exit":
        break

    response=model.invoke(user_input)
    chat_history.append(response.content)
    print("AI: ",response.content)