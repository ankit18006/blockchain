import tkinter as tk
from tkinter import messagebox, scrolledtext
import hashlib
import datetime

class BlockchainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Blockchain Ledger - Ankit")
        self.root.geometry("950x550")
        self.root.configure(bg="#283048")

        self.previous_hash = "0000"  # Genesis Hash
        self.block_number = 0
        self.transactions = []

        # ---- Left Form ----
        left_frame = tk.Frame(root, bg="#283048")
        left_frame.pack(side=tk.LEFT, fill=tk.Y, padx=20, pady=20)

        title = tk.Label(left_frame, text="Add Transaction", font=("Segoe UI", 18, "bold"), fg="white", bg="#283048")
        title.grid(row=0, column=0, columnspan=2, pady=10)

        tk.Label(left_frame, text="Sender:", font=("Segoe UI", 12), fg="white", bg="#283048").grid(row=1, column=0, sticky="e", pady=5)
        self.sender_entry = tk.Entry(left_frame, font=("Segoe UI", 12), width=20)
        self.sender_entry.grid(row=1, column=1, pady=5)

        tk.Label(left_frame, text="Receiver:", font=("Segoe UI", 12), fg="white", bg="#283048").grid(row=2, column=0, sticky="e", pady=5)
        self.receiver_entry = tk.Entry(left_frame, font=("Segoe UI", 12), width=20)
        self.receiver_entry.grid(row=2, column=1, pady=5)

        tk.Label(left_frame, text="Amount:", font=("Segoe UI", 12), fg="white", bg="#283048").grid(row=3, column=0, sticky="e", pady=5)
        self.amount_entry = tk.Entry(left_frame, font=("Segoe UI", 12), width=20)
        self.amount_entry.grid(row=3, column=1, pady=5)

        add_btn = tk.Button(left_frame, text="Add Block", font=("Segoe UI", 12, "bold"),
                            bg="#5078FF", fg="white", width=18, command=self.add_block)
        add_btn.grid(row=4, column=0, columnspan=2, pady=15)

        # ---- Right Ledger ----
        ledger_frame = tk.Frame(root, bg="#F5F5FA", bd=2, relief=tk.SOLID)
        ledger_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=10, pady=10)

        tk.Label(ledger_frame, text="Blockchain Ledger", font=("Segoe UI", 16, "bold"),
                 bg="#F5F5FA", fg="#141464").pack(pady=5)

        self.text_area = scrolledtext.ScrolledText(ledger_frame, wrap=tk.WORD, font=("Consolas", 11),
                                                   bg="#E1E6FF", fg="#000", height=25)
        self.text_area.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def add_block(self):
        sender = self.sender_entry.get().strip()
        receiver = self.receiver_entry.get().strip()
        amount = self.amount_entry.get().strip()

        if not sender or not receiver or not amount:
            messagebox.showerror("Error", "Please fill all fields!")
            return

        self.block_number += 1
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        data = f"Block:{self.block_number}|{sender}{receiver}{amount}{self.previous_hash}{timestamp}"
        block_hash = self.generate_hash(data)

        # Store block
        block_text = (
            f"\nBlock #{self.block_number}\n"
            f"Sender: {sender}\n"
            f"Receiver: {receiver}\n"
            f"Amount: {amount}\n"
            f"Timestamp: {timestamp}\n"
            f"Prev Hash: {self.previous_hash}\n"
            f"Hash: {block_hash}\n"
            f"{'-'*70}"
        )
        self.text_area.insert(tk.END, block_text + "\n")
        self.text_area.see(tk.END)

        # Update previous hash
        self.previous_hash = block_hash

        # Clear input
        self.sender_entry.delete(0, tk.END)
        self.receiver_entry.delete(0, tk.END)
        self.amount_entry.delete(0, tk.END)

    def generate_hash(self, data):
        return hashlib.sha256(data.encode()).hexdigest()


if __name__ == "__main__":
    root = tk.Tk()
    app = BlockchainApp(root)
    root.mainloop()
