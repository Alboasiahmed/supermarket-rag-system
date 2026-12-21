from openai import OpenAI 
from dotenv import load_dotenv

MODEL = "gpt-5.4-nano"

SYSTEM_PROMPT = """You help shoppers at a grocery store.
Use only the products listed in the message.
If none of them fit the question, say the store does not seem to stock it.
Do not write any prices. They are shown next to each product.
Answer only with JSON like this:
{"reply": "your short answer", "product_ids": ["barcode1", "barcode2"]}
"""


def build_messages(question, products):
    lines = []
    for barcode, name, price_cents in products:
        lines.append(f"{barcode} : {name}")

    product_list = "\n".join(lines)

    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": f"Question: {question}\n\nProducts:\n{product_list}"},
    ]


def ask_openai(question, products):
    load_dotenv()
    client = OpenAI()
    result = client.chat.completions.create(
        model=MODEL,
        messages=build_messages(question, products),
        response_format={"type": "json_object"},
        )
    return result.choices[0].message.content


if __name__ == "__main__":
    fake = [("111", "BASMATI RICE 10LB", 1999), ("222", "JEERA 100G", 249)]
    print(ask_openai("do you have cumin", fake))