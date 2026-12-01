import csv

KEEP = [
    "Barcode",
    "Description",
    "Extended_Desc",
    "Sell",
    "UnitOf_Measure",
    "Department",
    "Category_1",
    "Category_2",
    "Category_3",
    "Inactive",
]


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

              
    