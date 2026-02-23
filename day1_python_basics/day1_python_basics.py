import csv
from datetime import datetime


def main() -> None:
    rows = []
    with open('day1_python_basics/gold_sample.csv', newline='') as f:
        reader = csv.DictReader(f)
        columns = reader.fieldnames or []
        for r in reader:
            rows.append(
                {
                    'Date': datetime.strptime(r['Date'], '%Y-%m-%d'),
                    'Open': float(r['Open']),
                    'High': float(r['High']),
                    'Low': float(r['Low']),
                    'Close': float(r['Close']),
                    'Volume': int(r['Volume']),
                }
            )

    rows.sort(key=lambda x: x['Date'])

    print('=== Head (first 5 rows) ===')
    for item in rows[:5]:
        print(item)

    print('\n=== Columns ===')
    print(columns)

    # Daily return based on close price.
    rets = []
    prev_close = None
    for item in rows:
        if prev_close is None:
            ret = None
        else:
            ret = item['Close'] / prev_close - 1.0
        rets.append(ret)
        prev_close = item['Close']

    print('\n=== Daily Return Preview ===')
    for item, ret in list(zip(rows, rets))[:7]:
        print(item['Date'].date(), 'Close=', item['Close'], 'ret=', ret)

    valid_rets = [x for x in rets if x is not None]
    mean_ret = sum(valid_rets) / len(valid_rets)

    # Population std for Day 1 demo.
    variance = sum((x - mean_ret) ** 2 for x in valid_rets) / len(valid_rets)
    std_ret = variance ** 0.5

    print('\n=== Basic Stats ===')
    print(f'mean daily return: {mean_ret:.6f}')
    print(f'std daily return : {std_ret:.6f}')


if __name__ == '__main__':
    main()
