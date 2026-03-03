import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")

model = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.5)

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful, witty dictionary bot. "
               "Explain the word provided in simple terms, "
               "give a quirky example sentence, and list one synonym."),
    ("user", "Explain the word: {word}")
])

chain = prompt | model | StrOutputParser()

def explain_word(word):
    print(f"\n--- Result for '{word}' ---")
    response = chain.invoke({"word": word})
    print(response)

word = input("Enter a word")
explain_word(word)
