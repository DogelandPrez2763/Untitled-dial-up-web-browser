import time
import sys
import requests
from bs4 import BeautifulSoup
import urllib3
import re
import tkinter as tk
from tkinter import filedialog

def raw_url(url, length):
    # Disable that annoying SSL warning
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    # This "Header" makes you look like a real browser
    my_headers = {
      "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36"
    }

    # Add 'headers' and 'verify=False' to the request
    response = requests.get(url, headers=my_headers, verify=False)

    if response.status_code == 200:
        soup = BeautifulSoup(response.text, 'html.parser')

        # Remove junk (CSS, JS, Nav menus)
        for tag in soup(["script", "style", "nav", "footer", "header"]):
            tag.decompose()

        paragraphs = soup.find_all('p')
        message = "\n\n".join([p.get_text() for p in paragraphs])
        message = re.sub(r'\[.*?\]', '', message)  # Remove text in square brackets

        if length == "full":
            return(message)
        else:
            return(message[:int(length)])
    else:
        return(f"Error: Could not reach the site. Status code: {response.status_code}")

def baud_sim(text, baud_rate):
    """
    Simulates displaying text at a specific baud rate.

    Args:
        text (str): The string to display.
        baud_rate (int): The simulated baud rate (bits per second).
    """
    # Assuming 10 bits per character (1 start, 8 data, 1 stop bit)
    bits_per_character = 10

    # Calculate the time needed to transmit one character
    # (bits/char) / (bits/sec) = seconds/char
    time_per_character = bits_per_character / baud_rate

    print(f"Simulating {baud_rate} baud rate output (approx {1/time_per_character:.0f} chars/sec):")

    for char in text:
        # Print the character immediately
        print(char, end="", flush=True)
        # Wait for the appropriate duration
        time.sleep(time_per_character)

    print("\nDisplay complete.")

def main():
    website1 = input("Enter a website: ")

    if website1.startswith("http://") or website1.startswith("https://"):
        website2 = website1
    else:
        website2 = "https://" + website1
    
    length = input("Enter the number of characters to display: ")
    message = raw_url(website2, length)
    baud = int(input("Enter a baud rate to simulate (e.g., 110, 300, 1200, 2400, 4800, 9600, 14400, 28800, 33600, 56000): "))
    print("Simulating Dialup for " + website2 + " at " + str(baud) + " baud!")
    time.sleep(2)
    print("")
    baud_sim(message, baud)
    print("")
    print("Simulation complete. Thank you for using the Dial-up Internet Simulator!")
    # 1. Ask the user if they want to save
    save_choice = input("\nWould you like to save this page to a file? (y/n): ").lower()

    if save_choice == 'y':
        # This stops a blank window from appearing
        root = tk.Tk()
        root.withdraw()
        root.attributes("-topmost", True)  # Bring the dialog to the front

        # Open the "Save As" window
        file_path = filedialog.asksaveasfilename(
                defaultextension=".txt",
                filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
                title="Where should the browser save this page?"
            )

        if file_path:  # If the user didn't hit 'Cancel'
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(message)
            print(f"File saved to: {file_path}")

while True:
    main()
    again = input("\nWould you like to visit another website? (y/n): ").lower()
    if again != 'y':
        print("Goodbye!")
        sys.exit()