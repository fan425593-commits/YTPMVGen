# Simple entrypoint for the YTPMVGen scaffold
from ytpmvgen.gui import YTPMVGenApp
import tkinter as tk
import sys
import os

def main():
    root = tk.Tk()
    root.title("YTPMVGen")
    app = YTPMVGenApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()