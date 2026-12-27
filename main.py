from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_ollama import ChatOllama

load_dotenv()  # Load environment variables from .env file


def main():
    print("Hello from my-langchain-course!")
    information = "What is the capital of France? The capital of France is Paris."

    summmary_template = PromptTemplate(
        input_variables=["information"],
        template="Please provide a concise summary of the following information: {information}",
    )

    # llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")
    llm = ChatOllama(temperature=0, model="gpt-oss:20b")
    chain = summmary_template | llm

    result = chain.invoke({"information": information})
    print(result.content)

if __name__ == "__main__":
    main()
