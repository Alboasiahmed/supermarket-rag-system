from sentence_transformers import SentenceTransformer

from supermarket_rag_system.db import connect


def retrieve_products(conn):
    product = conn.execute("SELECT barcode, name FROM PRODUCTS WHERE active AND embedding IS NULL").fetchall()
    return product


def write_back_products(conn, embeddings, barcodes):
    sql = "UPDATE products SET embedding = %s::vector WHERE barcode = %s"
    pairs = []
    for embedding, barcode in zip(embeddings, barcodes):
        pairs.append((embedding.tolist(), barcode))
    with conn.cursor() as cur:
        cur.executemany(sql, pairs)


def embed_products(products):

    names = []
    barcodes = []

    for n in products:
        names.append(n[1])
        barcodes.append(n[0])

    model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    embeddings = model.encode(names)
    return embeddings, barcodes


if __name__ == "__main__":
    with connect() as conn:
        products = retrieve_products(conn)
        print(f"products to embed: {len(products)}")
        if not products:
            print("nothing to do")
        else:
            embeddings, barcodes = embed_products(products)
            write_back_products(conn, embeddings, barcodes)
            print(f"embedded {len(barcodes)} products")
