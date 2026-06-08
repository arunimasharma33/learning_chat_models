from dotenv import load_dotenv

load_dotenv()

from langchain.chat_models import init_chat_model
# model = init_chat_model("google_genai:gemini-2.5-flash-lite")

# response = model.invoke("What is the cricket?")

# model_groq = init_chat_model("groq:llama-3.1-8b-instant")
# response_groq = model_groq.invoke("What is machine learning?")

# print(response_groq.content)


from langchain_mistralai import ChatMistralAI
model_mis = init_chat_model("mistral-small-2506")
response_mis = model_mis.invoke("What is deep learning?")
print(response_mis.content)