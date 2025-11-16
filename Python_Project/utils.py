import os
import platform

def clear_screen():
    system_name = platform.system().lower()
    if "windows" in system_name:
        os.system("cls")
    else:
        os.system("clear")

def pause():
    input("\nPress Enter to continue...")
