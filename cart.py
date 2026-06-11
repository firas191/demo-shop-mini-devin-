def total(prices, discount=0):
    # BUG: discount is added instead of subtracted
    return sum(prices) + discount


def average(prices):
    return sum(prices) / len(prices)
