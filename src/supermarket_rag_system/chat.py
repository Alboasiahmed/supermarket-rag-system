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
