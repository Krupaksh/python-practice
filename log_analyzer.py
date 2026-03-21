def main():
    filename = input("Enter log file name: ")

    try:
        with open(filename, "r") as file:
            error_count = 0
            for line in file:
                if "ERROR" in line:
                    error_count += 1

        print(f"Total errors found: {error_count}")

    except FileNotFoundError:
        print("File not found.")


if __name__ == "__main__":
    main()
    ...
    
