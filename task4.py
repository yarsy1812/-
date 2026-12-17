def make_rating(students):
    names = sorted(students, key=lambda x: x[0].lower())
    rating = sorted(names, key=lambda x: x[1], reverse=True)
    return rating

def main():
    test1 = [("Борис", 80), ("анна", 95), ("Вера", 80), ("Глеб", 95)]
    test2 = []
    print(make_rating(test1))
    print("Исходный список:", test1)
    print(make_rating(test2))

if __name__ == "__main__":
    main()