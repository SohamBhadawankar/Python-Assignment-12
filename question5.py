def DisplayReverse():
    no = int(input("Enter a number: "))

    for i in range(no, 0, -1):
        print(i, end=" ")

DisplayReverse()