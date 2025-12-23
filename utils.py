# utils.py

def calculate_break_even(price):
    """Adds 20% markup to purchase price"""
    return price * 1.2


def find_bale(bales, bale_id):
    """Find a bale by ID"""
    for bale in bales:
        if bale.bale_id == bale_id:
            return bale
    return None


def stock_report(bales):
    """Returns total stock using len()"""
    return len(bales)
