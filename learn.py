import webbrowser
import os

def launch_calculator():
    # Get the absolute path of the html file
    html_file = os.path.abspath("index.html")
    print(f"Launching stylish calculator from: {html_file}")
    webbrowser.open(f"file://{html_file}")

if __name__ == "__main__":
    launch_calculator()
