import requests

URL = "https://www.okx.com/api/v5/market/tickers"

def get_prices():
    params = {"instType": "SPOT"}

    try:
        response = requests.get(
            URL,
            params=params,
            timeout=15
        )
        response.raise_for_status()

        data = response.json()

        if data.get("code") != "0":
            return []

        coins = []

        for item in data["data"]:
            symbol = item["instId"]

            if not symbol.endswith("-USDT"):
                continue

            price = float(item["last"])
            change = float(item["open24h"])

            if change == 0:
                continue

            percent = ((price - change) / change) * 100

            coins.append({
                "symbol": symbol.replace("-USDT", ""),
                "price": price,
                "change": percent,
                "volume": float(item["volCcy24h"])
            })

        coins.sort(
            key=lambda x: x["volume"],
            reverse=True
        )

        return coins

    except Exception as e:
        print("API Error:", e)
        return []


if __name__ == "__main__":
    prices = get_prices()

    for coin in prices[:20]:
        print(
            coin["symbol"],
            "$" + str(coin["price"]),
            round(coin["change"], 2), "%"
        )

    print("Total coins:", len(prices))
