from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatGroq(

    model_name="llama-3.1-8b-instant",

    temperature=0,

    max_tokens=1024
)