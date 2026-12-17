
import os
from dotenv import load_dotenv
from groq import Groq
from hindsight_client import Hindsight

load_dotenv()

BANK_ID = os.getenv("HINDSIGHT_BANK_ID", "recallx-ai")

groq = Groq(api_key=os.getenv("GROQ_API_KEY"))

memory = Hindsight(
    base_url=os.getenv("HINDSIGHT_BASE_URL", "https://api.hindsight.ai"),
    api_key=os.getenv("HINDSIGHT_API_KEY")
)

SYSTEM_PROMPT = """
You are RecallX AI, an intelligent customer support agent.

Your goals:
1. Be friendly, clear and professional.
2. Remember the customer's previous complaints.
3. Never recommend a solution that already failed.
4. Suggest practical next troubleshooting steps.
5. Never claim an issue is resolved unless the customer confirms it.
"""

def support_chat():
    print("\n====================================")
    print("       RECALLX AI SUPPORT")
    print(" Never forget a customer!")
    print("====================================")

    customer = input("\nEnter customer name: ").strip()

    if not customer:
        print("Customer name is required.")
        return

    print(f"\nWelcome, {customer}!")
    print("Type 'exit' to end the conversation.\n")

    while True:
        message = input("You: ").strip()

        if message.lower() == "exit":
            print("\nThank you for contacting RecallX AI!")
            break

        if not message:
            continue

        try:
            # Recall this customer's previous memories
            recalled = memory.recall(
                bank_id=BANK_ID,
                query=f"Customer {customer}: previous complaints, "
                      f"troubleshooting attempts and failed solutions."
            )

            memory_context = "\n".join(
                item.text for item in recalled.results
            ) or "No previous customer memories found."

            # Generate an answer using Groq
            response = groq.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {
                        "role": "system",
                        "content": f"Customer: {customer}\n"
                                   f"Previous memory:\n{memory_context}"
                    },
                    {"role": "user", "content": message}
                ],
                temperature=0.4
            )

            answer = response.choices[0].message.content

            print(f"\nRecallX AI: {answer}\n")

            # Store the interaction in Hindsight
            memory.retain(
                bank_id=BANK_ID,
                content=f"Customer: {customer}\n"
                        f"Customer message: {message}\n"
                        f"Agent response: {answer}",
                context=f"Customer support conversation with {customer}"
            )

        except Exception as error:
            print(f"\nError: {error}\n")

if __name__ == "__main__":
    support_chat()
