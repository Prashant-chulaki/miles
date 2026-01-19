import sys

def miles_to_kilometer(m):
    return m * 1.60934

def main():
    if len(sys.argv) > 1:
        m = float(sys.argv[1])
    else:
        m = float(input("Enter miles:"))

    result = miles_to_kilometer(m)
    print("Miles to Kilometer:", result)

if __name__ == "__main__":
    main()