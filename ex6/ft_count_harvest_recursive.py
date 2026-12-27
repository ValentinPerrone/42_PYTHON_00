def ft_count_harvest_recursive():
    time = int(input("Days until harvest: "))
    def step(i: int, time: int):
        if i == time:
            print("Day", i)
            print("Harvest time!")
        else:
            print("Day", i)
            step((i + 1), time)
    step(0, time)