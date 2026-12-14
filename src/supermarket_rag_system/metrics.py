def recall_at_5(found, correct):
    result = 0
    for n in found:
        if n in correct:
            result += 1
    return result / min(len(correct), 5)

def reciprocal_rank(found, correct):
    for position, barcode in enumerate(found, start=1):
        if barcode in correct:
            return 1/position
    return 0

