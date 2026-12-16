def merge(lists):
    scores = {}
    for barcodes in lists:
        for position, barcode in enumerate(barcodes, start=1):
            scores[barcode] = scores.get(barcode, 0) + 1 / (60 + position)
    return sorted(scores, key=scores.get, reverse=True)