import os
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox
def organize_files(folder_path):
    if not folder_path:
        messagebox.showwarning("warning","no folder selected")
        return
        try:
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)
    if os.path.isfile(file_path):
        _, extension = os.path.splitext(filename)
        extension = extension[1:]
        if extension:
            folder_name = os.path.join(folder_path, extension.upper())
            if not os.path.exists(folder_name):
                os.makedirs(folder_name)
                shutil.move(file_path, os.path.join(folder_name, filename))
                messagebox.showinfo("success","files have been organized")
                except extension as e:
                    messagebox.showerror("error"f"Something went wrong:\n{str(e)}")
                def select_folder():
                    folder_selected = filedialog.askdirectory()
                    if folder_selected:
                        organize_files(folder_selected)
                        root = tk.TK()
                        root.title("file organizer")
                        select_btn = tk.Button(root, text="select folder and organize", command=select_folder)
                        select_btn.pack(padx=20, pady=20)
                        root.mainloop()
            
                    