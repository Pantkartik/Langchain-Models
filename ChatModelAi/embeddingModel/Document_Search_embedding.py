# requirements: 
# sklearn , cosine similarity , embedding model for query and document , numpy 

from langchain_huggingface import HuggingFaceEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from dotenv import load_dotenv


load_dotenv()

# making model
embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

document = [
    "Virat kohli is a indian cricket who is a captain of india team ",
    "Ms dhone bole jo kkoyal bagao me bago",
    "Rohit sharma hit a six on the last ball ",
    "Abhishek sharma is a young cricketer",
    "Yashasvi jashwal is a young cricketer",
    "Rishabh pant is a wicketkeeper and batsman"
]

query = "who is a captain of indian team"

# embedding the document and query using model
embedded_document = embedding.embed_documents(document)
embedded_query = embedding.embed_query(query)

# similarity of the vector
scores = cosine_similarity([embedded_query], embedded_document)[0]
index, score = sorted(list(enumerate(scores)), key=lambda x: x[1])[-1]

print(query)
print(document[index])
print(f"similarity score is {score}")

