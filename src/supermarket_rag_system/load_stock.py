import csv

KEEP = ["Barcode", "Description", "Sell", "Inactive"]


def read_stock(path):
    products = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            product = {}
            for column in KEEP:
                product[column] = row[column]
            products.append(product)
    return products


def clean_stock(rows):
    products = []
    skipped = 0
    for row in rows:
        barcode = row["Barcode"].strip()
        name = row["Description"].strip()
        price = row["Sell"].strip()

        if row["Inactive"].strip() == "1" or barcode == "" or name == "" or price == "":
            skipped += 1
            continue

        try:
            price_cents = round(float(price) * 100)
        except ValueError:
            skipped += 1
            continue
        if price_cents == 0:
            skipped += 1
            continue
        products.append({"barcode": barcode, "name": name, "price_cents": price_cents})
    return products, skipped


def write_products(products, path):
    with open(path, "w", encoding="utf-8") as f:
        f.write("barcode\tname\tprice_cents\n")
        for p in products:
            f.write(f"{p['barcode']}\t{p['name']}\t{p['price_cents']}\n")


if __name__ == "__main__":
    rows = read_stock("data/raw/Stock.txt")
    products, skipped = clean_stock(rows)
    write_products(products, "data/processed/products.tsv")
    print(f"kept {len(products)}, skipped {skipped}")