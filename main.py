from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
import os

# Load .env
load_dotenv()

# Initialize Model
model = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

# New Prompt Template syntax (2024+)
prompt = PromptTemplate(
    input_variables=["topic", "language"],
    template="""
Write a professional LinkedIn post on the topic: "{topic}"
Language: {language}

Requirements:
- 2 to 4 paragraphs
- Professional LinkedIn tone
- Engaging and structured

Generate the full post now.
"""
)

def generate_post(topic, language):
    # Create the final prompt text
    final_prompt = prompt.format(topic=topic, language=language)

    # Use model.invoke instead of old chain.run
    response = model.invoke(final_prompt)
    return response.content

if __name__ == "__main__":
    print("=== LinkedIn Post Generator ===")
    topic = input("Enter the topic of the post: ")
    language = input("Enter the language: ")

    print("\n--- Generated LinkedIn Post ---\n")
    print(generate_post(topic, language))
