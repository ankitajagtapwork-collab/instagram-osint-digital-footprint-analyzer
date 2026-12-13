
import os
import sys
from pathlib import Path

from PIL import Image, ImageDraw

from config import PROJECT_NAME, VERSION, REPORT_FOLDER
from modules.profile_analyzer import analyze_profile
from modules.post_analyzer import analyze_post
from modules.hashtag_analyzer import analyze_hashtags
from modules.investigation_manager import InvestigationManager
from modules.analytics_engine import generate_analytics
from modules.csv_exporter import export_csv
from modules.statistics import calculate_statistics
from modules.pdf_report_generator import generate_pdf


manager = InvestigationManager(REPORT_FOLDER)





def display_banner():
    import shutil
    from PIL import Image, ImageDraw

    size = 128

    # High-resolution Instagram camera mask
    mask = Image.new("L", (size, size), 0)
    draw = ImageDraw.Draw(mask)

    draw.rounded_rectangle(
        (10, 10, 118, 118),
        radius=30,
        outline=255,
        width=13
    )

    draw.ellipse(
        (38, 38, 90, 90),
        outline=255,
        width=13
    )

    draw.ellipse((91, 25, 106, 40), fill=255)

    # Fine ASCII character texture
    characters = " .,:;irsXA253hMHGS#9B&@"

    colors = [
        (255, 190, 45),
        (255, 105, 55),
        (245, 45, 120),
        (190, 45, 180),
        (105, 65, 225)
    ]

    def gradient(t):
        position = t * (len(colors) - 1)
        index = min(int(position), len(colors) - 2)
        fraction = position - index

        return tuple(
            int(colors[index][i] * (1 - fraction)
                + colors[index + 1][i] * fraction)
            for i in range(3)
        )

    terminal_width = shutil.get_terminal_size((100, 30)).columns
    output_width = min(64, terminal_width - 4)
    output_height = 32

    cell_width = size / output_width
    cell_height = size / output_height

    print("\n")

    for row in range(output_height):
        line = ""

        for col in range(output_width):
            x0 = int(col * cell_width)
            x1 = max(x0 + 1, int((col + 1) * cell_width))
            y0 = int(row * cell_height)
            y1 = max(y0 + 1, int((row + 1) * cell_height))

            region = mask.crop((x0, y0, x1, y1))
            coverage = sum(region.getdata()) / (
                255 * region.width * region.height
            )

            if coverage < 0.04:
                line += " "
                continue

            index = min(
                int(coverage * (len(characters) - 1)),
                len(characters) - 1
            )

            t = (col / max(output_width - 1, 1)
                 + row / max(output_height - 1, 1)) / 2

            r, g, b = gradient(t)

            line += (
                f"\033[38;2;{r};{g};{b}m"
                + characters[index]
            )

        print(line + "\033[0m")

    print("\n")
    print("\033[96mInstagram OSINT & Digital Footprint Analyzer\033[0m")
    print("\033[97mVersion 2.0.0\033[0m")
    print("=" * 75)






def display_menu():
    print("\n\033[96mMAIN MENU\033[0m")
    print("-" * 55)
    print("1. Instagram Profile Analysis")
    print("2. Public Post Analysis")
    print("3. Hashtag Analysis")
    print("4. Generate Investigation Report")
    print("5. Investigation History")
    print("6. Investigation Analytics")
    print("7. Export Investigation to CSV")
    print("8. View Investigation Statistics")
    print("9. Exit")
    print("-" * 55)


def display_result(result):
    print("\n" + "=" * 55)
    print("ANALYSIS RESULT")
    print("=" * 55)

    for key, value in result.items():
        if key != "notes":
            print(f"\n{key.replace('_', ' ').title()}: {value}")

    if result.get("notes"):
        print("\nNotes:")
        for note in result["notes"]:
            print(f"- {note}")

    manager.add(result)
    print("\n\033[92mAnalysis added to current investigation.\033[0m")


def generate_investigation_report():
    if not manager.has_data():
        print("\nNo investigation data available.")
        return

    filepath = manager.save()
    data = manager.load(filepath)

    pdf_path = Path(REPORT_FOLDER) / (
        Path(filepath).stem + ".pdf"
    )

    generate_pdf(data, pdf_path)

    print(f"\nJSON report: {filepath}")
    print(f"PDF report:  {pdf_path}")


def investigation_history():
    reports = manager.list_reports()

    if not reports:
        print("\nNo saved investigations found.")
        return

    print("\nSAVED INVESTIGATIONS")
    print("-" * 55)

    for index, report in enumerate(reports, 1):
        print(f"{index}. {report.name}")


def display_analytics():
    if not manager.has_data():
        print("\nNo investigation data available.")
        return

    data = generate_analytics(manager.current)

    print("\nINVESTIGATION ANALYTICS")
    print("-" * 55)

    for key, value in data.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def export_investigation():
    if not manager.has_data():
        print("\nNo investigation data available.")
        return

    filepath = Path(REPORT_FOLDER) / "investigation_export.csv"
    export_csv(manager.current, filepath)

    print(f"\nCSV exported successfully: {filepath}")


def display_statistics():
    if not manager.has_data():
        print("\nNo investigation data available.")
        return

    data = calculate_statistics(manager.current)

    print("\nINVESTIGATION STATISTICS")
    print("-" * 55)

    for key, value in data.items():
        print(f"{key.replace('_', ' ').title()}: {value}")


def pause():
    input("\nPress Enter to continue...")


def main():
    os.makedirs(REPORT_FOLDER, exist_ok=True)

    while True:
        os.system("cls" if os.name == "nt" else "clear")

        display_banner()
        display_menu()

        choice = input("\nSelect an option (1-9): ").strip()

        try:
            if choice == "1":
                display_result(analyze_profile())
                pause()

            elif choice == "2":
                display_result(analyze_post())
                pause()

            elif choice == "3":
                display_result(analyze_hashtags())
                pause()

            elif choice == "4":
                generate_investigation_report()
                pause()

            elif choice == "5":
                investigation_history()
                pause()

            elif choice == "6":
                display_analytics()
                pause()

            elif choice == "7":
                export_investigation()
                pause()

            elif choice == "8":
                display_statistics()
                pause()

            elif choice == "9":
                print("\nExiting application. Goodbye!")
                break

            else:
                print("\nInvalid choice. Select 1-9.")
                pause()

        except Exception as error:
            print(f"\nError: {error}")
            pause()


if __name__ == "__main__":
    main()
