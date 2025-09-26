import tkinter as tk
from tkinter import filedialog, Listbox, Scrollbar, END

class FileBrowser(tk.Frame):
    def __init__(self, master, title, filetypes=None):
        super().__init__(master, bd=1, relief=tk.RIDGE, padx=6, pady=6)
        self.title = title
        self.filetypes = filetypes
        tk.Label(self, text=title).pack(anchor="w")
        btn_frame = tk.Frame(self)
        btn_frame.pack(fill=tk.X)
        tk.Button(btn_frame, text="Browse", command=self.browse).pack(side=tk.LEFT)
        tk.Button(btn_frame, text="Clear", command=self.clear).pack(side=tk.LEFT, padx=6)
        list_frame = tk.Frame(self)
        list_frame.pack(fill=tk.BOTH, expand=True)
        self.listbox = Listbox(list_frame, selectmode=tk.EXTENDED, height=5)
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        sb = Scrollbar(list_frame, orient="vertical", command=self.listbox.yview)
        sb.pack(side=tk.LEFT, fill=tk.Y)
        self.listbox.config(yscrollcommand=sb.set)

    def browse(self):
        paths = filedialog.askopenfilenames(title=f"Select files for {self.title}", filetypes=self.filetypes or [("All files", "*.*")])
        for p in paths:
            self.listbox.insert(END, p)

    def clear(self):
        self.listbox.delete(0, END)

    def get_selected_files(self):
        return [self.listbox.get(i) for i in self.listbox.curselection()]

    def get_all_files(self):
        return [self.listbox.get(i) for i in range(self.listbox.size())]