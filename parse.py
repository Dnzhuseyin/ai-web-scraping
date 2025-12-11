# parse.py
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

template = (
    "You are tasked with extracting specific information from the following text content:\n\n"
    "{dom_content}\n\n"
    "Instructions:\n"
    "1. Extract ONLY the information that matches this description: {parse_description}\n"
    "2. Do NOT add comments or explanations.\n"
    "3. If no information is found, return an empty string.\n"
    "4. Output ONLY the extracted data.\n"
)

model = OllamaLLM(model='llama3.1')

def parse_with_ollama(dom_chunks, parse_description):
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | model

    parsed_results = []

    for i, chunk in enumerate(dom_chunks, start=1):
        response = chain.invoke(
            {
                "dom_content": chunk,
                "parse_description": parse_description
            }
        )
        print(f"Parsed batch {i} of {len(dom_chunks)}")
        parsed_results.append(response)

    return "\n".join(parsed_results)
