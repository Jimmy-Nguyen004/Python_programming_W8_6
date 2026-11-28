from svgwrite import Drawing
from drawLib import drawSquare, drawCircle, saveSvg


def ask_choice() -> int:
    choice = input("Your choice: ")
    try:
        return int(choice)
    except ValueError:
        return -1


def ask_square(PDwg: Drawing) -> None:
    print("Insert square")
    left = float(input("- Left edge position: "))
    top = float(input("- Top edge position: "))
    side_length = float(input("- Side length: "))
    fill_color = input("- Fill color: ")
    stroke_color = input("- Stroke color: ")
    drawSquare(PDwg, left, top, side_length, fill_color, stroke_color)
    return None


def ask_circle(PDwg: Drawing) -> None:
    print("Insert circle")
    center_x = float(input("- Center X coord: "))
    center_y = float(input("- Center Y coord: "))
    radius = float(input("- Radius: "))
    fill_color = input("- Fill color: ")
    stroke_color = input("- Stroke color: ")
    drawCircle(PDwg, center_x, center_y, radius, fill_color, stroke_color)
    return None


def ask_save(PDwg: Drawing) -> None:
    filename = input("Insert filename: ")
    print('Saving file to "{}"'.format(filename))
    answer = input("Proceed (y/n)?: ")
    if answer.strip().lower() == "y":
        saveSvg(PDwg, filename)
        print("Vector saved successfully!")
    else:
        print("Saving cancelled.")
    return None


def main() -> None:
    dwg = Drawing()
    print("Program starting.")
    while True:
        print("Options:")
        print("1 - Draw square")
        print("2 - Draw circle")
        print("3 - Save svg")
        print("0 - Exit")
        choice = ask_choice()
        try:
            if choice == 1:
                ask_square(dwg)
            elif choice == 2:
                ask_circle(dwg)
            elif choice == 3:
                ask_save(dwg)
            elif choice == 0:
                print("Exiting program.")
                print()
                break
            else:
                print("Unknown option!")
        except ValueError:
            print("Invalid number!")
        print()
    print("Program ending.")
    return None


if __name__ == "__main__":
    main()
