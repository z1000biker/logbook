import tkinter as tk
from tkinter import messagebox, scrolledtext, filedialog
from datetime import datetime
import json
import os

class DigitalDiary:
    def __init__(self, root):
        self.root = root
        self.root.title("Σύστημα Αναστοχαστικού Ημερολογίου - Μαθητεία Πληροφορικής")
        self.root.geometry("600x700")
        self.root.configure(bg="#e1e8f0")

        # Επικεφαλίδα
        self.header = tk.Label(root, text="Ημερολόγιο Μαθητείας ΕΠΑΛ", 
                               font=("Helvetica", 16, "bold"), bg="#2c3e50", fg="white", pady=10)
        self.header.pack(fill=tk.X)

        # Frame για τα στοιχεία εισαγωγής
        self.main_frame = tk.Frame(root, bg="#e1e8f0", padx=20, pady=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        # Πεδίο Ημερομηνίας (Προσυμπληρωμένο)
        tk.Label(self.main_frame, text="Ημερομηνία:", font=("Arial", 10, "bold"), bg="#e1e8f0").grid(row=0, column=0, sticky="w")
        self.entry_date = tk.Entry(self.main_frame, width=20)
        self.entry_date.insert(0, datetime.now().strftime("%d/%m/%Y"))
        self.entry_date.grid(row=0, column=1, sticky="w", pady=5)

        # Πεδίο Θεματικής Ενότητας
        tk.Label(self.main_frame, text="Θεματική Ενότητα:", font=("Arial", 10, "bold"), bg="#e1e8f0").grid(row=1, column=0, sticky="w")
        self.entry_topic = tk.Entry(self.main_frame, width=40)
        self.entry_topic.grid(row=1, column=1, sticky="w", pady=5)

        # Πεδίο Αναστοχασμού (ScrolledText για μεγάλες περιγραφές)
        tk.Label(self.main_frame, text="Αναστοχασμός & Σχόλια:", font=("Arial", 10, "bold"), bg="#e1e8f0").grid(row=2, column=0, sticky="nw")
        self.text_reflect = scrolledtext.ScrolledText(self.main_frame, width=45, height=15, font=("Consolas", 10))
        self.text_reflect.grid(row=2, column=1, pady=10)

        # Frame Κουμπιών
        self.btn_frame = tk.Frame(root, bg="#e1e8f0", pady=20)
        self.btn_frame.pack(fill=tk.X)

        self.btn_save = tk.Button(self.btn_frame, text="Αποθήκευση (JSON)", command=self.save_data, 
                                  bg="#27ae60", fg="white", width=15, font=("Arial", 10, "bold"))
        self.btn_save.pack(side=tk.LEFT, padx=50)

        self.btn_export = tk.Button(self.btn_frame, text="Εξαγωγή σε Text", command=self.export_txt, 
                                    bg="#2980b9", fg="white", width=15, font=("Arial", 10, "bold"))
        self.btn_export.pack(side=tk.RIGHT, padx=50)

    def save_data(self):

        data = {
            "date": self.entry_date.get(),
            "topic": self.entry_topic.get(),
            "reflection": self.text_reflect.get("1.0", tk.END).strip()
        }
        
        if not data["topic"] or not data["reflection"]:
            messagebox.showwarning("Προσοχή", "Όλα τα πεδία είναι υποχρεωτικά!")
            return

        try:
            with open("diary_data.json", "a", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False)
                f.write("\n")
            messagebox.showinfo("Επιτυχία", "Η εγγραφή αποθηκεύτηκε τοπικά.")
            self.clear_fields()
        except Exception as e:
            messagebox.showerror("Σφάλμα", f"Πρόβλημα κατά την αποθήκευση: {e}")

    def export_txt(self):
        content = f"ΗΜΕΡΟΛΟΓΙΟ ΜΑΘΗΤΕΙΑΣ\nΗμερομηνία: {self.entry_date.get()}\nΘέμα: {self.entry_topic.get()}\n\nΑναστοχασμός:\n{self.text_reflect.get('1.0', tk.END)}"
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            with open(file_path, "w", encoding="utf-8") as f:
                f.write(content)
            messagebox.showinfo("Εξαγωγή", "Το αρχείο δημιουργήθηκε με επιτυχία.")

    def clear_fields(self):
        self.entry_topic.delete(0, tk.END)
        self.text_reflect.delete("1.0", tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = DigitalDiary(root)
    root.mainloop()
