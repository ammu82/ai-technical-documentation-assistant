
from app.services.retrieval import retrieve_chunks
from app.services.llm_service import generate_answer


def ask_question(question, language="English"):

    print("\nSearching PDF for relevant information...")

    # Retrieve relevant document content
    chunks = retrieve_chunks(question, top_k=3)

    if not chunks:
        return generate_answer(
            f"No relevant document information was found. "
            f"Explain this to the user in {language}."
        )

    context = "\n".join(chunks)

    prompt = f"""
You are an AI Technical Documentation Assistant.

IMPORTANT INSTRUCTIONS:
1. Answer using only the provided PDF context.
2. Do not invent information.
3. If the answer is missing, clearly say it is unavailable.
4. Explain in simple language.
5. Write the complete answer in {language}.
6. Keep technical terms, program names and code accurate.
7. If the user asks for a program, preserve the programming syntax.

PDF CONTEXT:
{context}

USER QUESTION:
{question}

ANSWER LANGUAGE:
{language}

Generate the answer in {language}.
"""

    print(f"Generating answer in {language}...")

    return generate_answer(prompt)







