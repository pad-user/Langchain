from langchain_openai import ChatOpenAI


# LangSmith tracing is enabled through environment variables in your terminal.
# Keep this file free of API keys and tracing setup code.
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

prompts = [
    "In one sentence, explain what LangChain does.",
    "Give three practical uses of LangSmith when debugging an LLM application.",
    (
        "Explain how LangChain and LangSmith work together. Use a short example "
        "with a customer-support chatbot, and finish with one debugging tip."
    ),
]

for index, prompt in enumerate(prompts, start=1):
    response = llm.invoke(prompt)
    print(f"\n--- Run {index} ---")
    print(f"Prompt: {prompt}")
    print(f"Answer: {response.content}")