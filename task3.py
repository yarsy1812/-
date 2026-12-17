def select_orders(codes):
    clean = []
    for item in codes:
        clean.append(item.strip().upper())
    codes1 = list(filter(lambda s: len(s) == 8 and s[:4] == "ORD-" and s[4:].isdigit(),clean))
    return codes1

def main():
    test1 = [" ord-0123 ", "ORD-77", "abc-1234", "Ord-9981", "ORD-12A4"]
    test2 = []
    print(select_orders(test1))
    print(select_orders(test2))

if __name__ == "__main__":
    main()