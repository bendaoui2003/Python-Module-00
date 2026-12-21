def ft_count_harvest_recursive():
    a = int(input("Days until harvest: "))
    b = 1

    def helpe(a, b):
        if a == 0:
            print("Harvest time!")
            return
        print("Day ", b)
        helpe(a - 1, b + 1)

    helpe(a, b)
