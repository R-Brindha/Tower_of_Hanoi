def tower_of_hanoi(n, source, auxiliary, target):
    if n == 1:
        print(f"Move disk 1 from {source} to {target}")
        return
    tower_of_hanoi(n - 1, source, target, auxiliary)
    print(f"Move disk {n} from {source} to {target}")
    tower_of_hanoi(n - 1, auxiliary, source, target)


if __name__ == "__main__":
    print("Welcome to the Tower of Hanoi Solver")
    try:
        num_disks = int(input("Enter the number of disks: "))
        print("\nThe moves involved are:\n")
        tower_of_hanoi(num_disks, 'A', 'B', 'C')
    except ValueError:
        print("Please enter a valid integer number of disks.")
