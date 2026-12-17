def clean_names(text):
    a=text.strip().split()
    if a == []:
        return ""
    clean=[]
    for word in a:
        clean.append(word.title())
    res=", ".join(clean)
    return res
def main():
    res1 = "  аННА   иВАН    МАРИЯ  "
    res2 = "   пЕТР  "
    res3 = "    "
    print(clean_names(res1))
    print(clean_names(res2))
    print(clean_names(res3))
if __name__ == "__main__":
    main()