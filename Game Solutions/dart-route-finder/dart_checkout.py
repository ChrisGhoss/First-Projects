def get_current_score():
    bogey = [159, 162, 163, 165, 166, 168, 169]
    while True:
        try:
            score = int(input("Enter your remaining score: "))
            if score >= 2:
                if score <= 170:
                    if score not in bogey:
                        return score
                    else:
                        print("Not possible with 3 darts or less")
                else:
                    print("Score needs to be under or equal to 170")
            else:
                print("Score cannot be below 2")
        except:
            print("Please enter a valid integer.")

def check_values(score):
    all = [60, 57, 54, 51, 50, 48, 45, 42, 40, 39, 38, 36, 34, 33, 32, 30, 28, 27, 26, 25, 24, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    doubles = [40, 32, 24, 50, 38, 36, 34, 30, 28, 26, 22, 20, 18, 16, 14, 12, 10, 8, 6, 4, 2]
    if score == 50:
        return "BULL"
    if score in doubles:
        return f"D{int(score/2)}"
    for dart1 in all:
        diff = score - dart1
        if diff in doubles:
            return f"{dart1}, D{int(diff/2)}"

def main():
    print(check_values(get_current_score()))

if __name__ == "__main__":
    main()