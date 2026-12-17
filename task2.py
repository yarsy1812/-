def parse_item(line):
    code, sep1, rest = line.partition("|")
    if sep1 == "":
        return None
    name, sep2, count_str = rest.partition("|")
    if sep2 == "":
        return None
    if "|" in count_str:
        return None
    code = code.strip()
    name = name.strip()
    count_str = count_str.strip()
    if code == "" or name == "" or count_str == "":
        return None
    if not count_str.isdigit():
        return None
    count = int(count_str)
    if count <= 0:
        return None
    return (code.upper(), name, count)

def main():
    test1 = "  bk-12 | Тетрадь | 4 "
    test2 = " pen-1|Ручка|0"
    test3 = "a-3|Ластик|два"
    test4 = "x-2|Папка"
    print(parse_item(test1))
    print(parse_item(test2))
    print(parse_item(test3))
    print(parse_item(test4))

if __name__ == "__main__":
    main()