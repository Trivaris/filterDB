import pandas as pd
import tkinter as tk
import ttkbootstrap as ttk
from tkinter import filedialog
from ttkbootstrap.constants import YES, BOTH, LEFT, RIGHT, X, Y, W, PRIMARY
from tkinter import messagebox

class App(ttk.Window):
    def __init__(self):
        super().__init__(themename="darkly")
        
        self.geometry("400x100")
        self.title('Sales Data Cleaner')

        self.original_table = pd.read_csv("csv/sales.csv", header=None)

        self.table = self.original_table.copy()
        
        self.headers = self.table.columns.tolist()
        self.deadzone = tk.IntVar(self, value=1)

        self.create_widgets()

    def create_widgets(self):
        main_frame = ttk.Frame(self, padding=20)
        main_frame.pack(fill=BOTH, expand=YES)

        file_frame = ttk.LabelFrame(main_frame, text=" 0. Load File ", padding=10)
        file_frame.pack(fill=X, pady=(0, 20))

        self.file_label = ttk.Label(file_frame, text="No file selected")
        self.file_label.pack(side=LEFT, padx=5, fill=X, expand=YES)

        btn_browse = ttk.Button(file_frame, text="Browse", command=self.load_file, bootstyle="info")
        btn_browse.pack(side=RIGHT, padx=5)

        header_frame = ttk.LabelFrame(main_frame, text=" 1. Fix Header ", padding=10)
        header_frame.pack(fill=X, pady=(0, 20))

        lbl = ttk.Label(header_frame, text="Header Row Index:")
        lbl.pack(side=LEFT, padx=5)

        vcmd = (self.register(self.validate_int), '%P')
        ent = ttk.Entry(header_frame, textvariable=self.deadzone, validate="key", validatecommand=vcmd, width=5)
        ent.pack(side=LEFT, padx=5)

        btn_set = ttk.Button(header_frame, text='Set Header', command=self.update_header, bootstyle=PRIMARY)
        btn_set.pack(side=LEFT, padx=5)

        filter_frame = ttk.LabelFrame(main_frame, text=" 2. Filter Duplicates ", padding=10)
        filter_frame.pack(fill=BOTH, expand=YES)

        lbl_select = ttk.Label(filter_frame, text="Select columns to check:")
        lbl_select.pack(anchor=W, pady=5)

        list_frame = ttk.Frame(filter_frame)
        list_frame.pack(fill=BOTH, expand=YES, pady=5)

        scrollbar = ttk.Scrollbar(list_frame, bootstyle="rounded")
        scrollbar.pack(side=RIGHT, fill=Y)

        self.listbox = tk.Listbox(list_frame, selectmode='multiple', height=6, yscrollcommand=scrollbar.set, font=("Segoe UI", 10), bd=0, highlightthickness=1)
        self.listbox.pack(side=LEFT, fill=BOTH, expand=YES)
        
        scrollbar.config(command=self.listbox.yview)

        btn_filter = ttk.Button(filter_frame, text="Remove Duplicates", command=self.apply_filter, bootstyle="success-outline")
        btn_filter.pack(fill=X, pady=10)

    def validate_int(self, proposed_value):
        return proposed_value == "" or proposed_value.isdigit()
    
    def load_file(self):
        file_path = filedialog.askopenfilename(filetypes=[("CSV Files", "*.csv")])
        if file_path:
            try:
                self.filename = file_path
                self.file_label.config(text=file_path.split("/")[-1]) # Show just filename
                self.original_table = pd.read_csv(self.filename, header=None)
                self.table = self.original_table.copy()
                self.refresh_listbox()
                self.update_header() # Trigger header fix immediately upon load
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load file: {e}")

    def update_header(self):
        val = self.deadzone.get()
        if not val: return

        if self.original_table is None: return
        
        self.table = self.original_table.copy()

        if val >= len(self.table):
            messagebox.showerror("Error", "Row index out of range")
            return

        new_header = self.table.iloc[val]
        self.table = self.table[val+1:]
        self.table.columns = new_header
        self.table = self.table.reset_index(drop=True)
        self.refresh_listbox()

    def refresh_listbox(self):
        self.listbox.delete(0, tk.END)
        for col in self.table.columns:
            self.listbox.insert(tk.END, col)

    def apply_filter(self):
        if self.table is None: return

        selected_indices = self.listbox.curselection()
        selected_cols = [self.listbox.get(i) for i in selected_indices]

        if not selected_cols:
            filtered = self.table.drop_duplicates()
        else :
            filtered = self.table.drop_duplicates(subset=selected_cols)
        
        save_path = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV Files", "*.csv")])
        if save_path:
            filtered.to_csv(save_path, index=False)
            messagebox.showinfo("Success", f"Filtered data saved to {save_path}")

if __name__ == "__main__":
    app = App()
    app.mainloop()