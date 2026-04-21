# ***************************************************************************************
#  Payroll Calculator  
#  A simple and easy application using Python + Tkinter
# ***************************************************************************************

import tkinter as tk
from tkinter import messagebox
import csv, os
from datetime import datetime

# ── Global Variables ──────────────────────────────────────────────────────────────────────
employee   = None   # Stores employee data after loading
calculated = False  # Becomes True after a successful calculation
result     = {}     # Stores gross, tax, and net for use in the invoice

# ***************************************************************************************
#  Function 1 — Load employee data from a CSV file
# ***************************************************************************************
def load_employee():
    global employee
    emp_id = id_entry.get().strip()  # Read employee ID from the input field

    # Check that the field is not empty
    if not emp_id:
        messagebox.showerror("Error", "Please enter an Employee ID.")
        return

    # Check if the CSV file exists
    if not os.path.exists("employees.csv"):
        messagebox.showerror("Error", "employees.csv not found in the same folder.")
        return

    try:
        with open("employees.csv", newline="") as f:
            for row in csv.DictReader(f):
                if row["EmpId"].strip() == emp_id:  # Search for the employee by ID
                    employee = row
                    # Display the employee's name, hourly rate, and tax rate
                    name_lbl.config(text=f"Name : {row['Name']}")
                    info_lbl.config(text=f"Rate : £{float(row['HourlyRate']):.2f}/hr   Tax : {float(row['TaxRate'])*100:.0f}%")
                    return

        # If the employee ID was not found in the file
        messagebox.showwarning("Not Found", f"No employee found with ID: {emp_id}")
        employee = None

    except Exception as e:
        messagebox.showerror("File Error", f"Could not read CSV file:\n{e}")

# ***************************************************************************************
#  Function — Display all employee IDs from the file
# ***************************************************************************************
def show_all_ids():
    if not os.path.exists("employees.csv"):  # Check if the file exists
        messagebox.showerror("Error", "employees.csv not found.")
        return

    try:
        ids = []
        with open("employees.csv", newline="") as f:
            for row in csv.DictReader(f):
                ids.append(f"{row['EmpId']}  —  {row['Name']}")  # Collect IDs and names

        if ids:
            messagebox.showinfo("All Employee IDs", "\n".join(ids))
        else:
            messagebox.showinfo("Empty", "No employees found in CSV.")

    except Exception as e:
        messagebox.showerror("Error", f"Could not read CSV file:\n{e}")

# ***************************************************************************************
#  Function 2 — Calculate gross salary, tax, and net pay
# ***************************************************************************************
def calculate():
    global calculated, result

    # Ensure employee data is loaded before calculating
    if not employee:
        messagebox.showwarning("Warning", "Please load an employee first.")
        return

    try:
        # Read inputs and convert them to floating-point numbers
        hours      = float(hours_entry.get() or 0)
        bonus      = float(bonus_entry.get() or 0)
        deductions = float(deduct_entry.get() or 0)
    except ValueError:
        messagebox.showerror("Input Error", "Hours, Bonus, and Deductions must be numbers.")
        return

    # Check for negative values
    if hours < 0 or bonus < 0 or deductions < 0:
        # Prevent calculation if any value is negative
        messagebox.showerror("Invalid Input", "Negative values are not allowed.")
        return

    # Calculate gross salary
    gross = (hours * float(employee["HourlyRate"])) + bonus
    # Calculate tax
    tax   = gross * float(employee["TaxRate"])
    # Calculate net pay
    net   = gross - tax - deductions

    # Display the results on screen
    gross_lbl.config(text=f"Gross Salary :  £{gross:,.2f}")
    tax_lbl.config(text=f"Tax Deducted :  £{tax:,.2f}")
    net_lbl.config(text=f"Net Pay      :  £{net:,.2f}")

    # Save results to the global variable for use in the invoice
    result = {
        "hours": hours, "bonus": bonus, "deductions": deductions,
        "gross": gross, "tax": tax, "net": net
    }
    calculated = True

# ***************************************************************************************
#  Function 3 — Display the invoice inside the interface
# ***************************************************************************************
def generate_invoice():
    # Ensure calculation is done before generating the invoice
    if not calculated:
        messagebox.showwarning("Warning", "Please calculate the salary first.")
        return

    # Invoice text content
    content = (
        "=" * 38 + "\n"
        "          EMPLOYEE INVOICE\n"
        "=" * 38 + "\n"
        f"Date          : {datetime.now().strftime('%d %B %Y')}\n"
        f"Employee ID   : {employee['EmpId']}\n"
        f"Employee Name : {employee['Name']}\n"
        f"Hourly Rate   : £{float(employee['HourlyRate']):.2f}\n"
        "-" * 38 + "\n"
        f"Hours Worked  : {result['hours']:.1f} hrs\n"
        f"Bonus         : £{result['bonus']:,.2f}\n"
        f"Gross Salary  : £{result['gross']:,.2f}\n"
        "-" * 38 + "\n"
        f"Tax           : £{result['tax']:,.2f}\n"
        f"Deductions    : £{result['deductions']:,.2f}\n"
        "-" * 38 + "\n"
        f"NET SALARY    : £{result['net']:,.2f}\n"
        "=" * 38 + "\n"
    )

    # Display invoice details inside the white text box
    invoice_box.config(state="normal")    # Temporarily enable writing
    invoice_box.delete("1.0", "end")      # Clear old content
    invoice_box.insert("end", content)    # Insert invoice text
    invoice_box.config(state="disabled")  # Prevent user from editing

# ***************************************************************************************
#  GUI Setup — Building the graphical user interface
# ***************************************************************************************
win = tk.Tk()
win.title("Payroll Calculator")
win.geometry("360x880")
win.config(bg="#1e1e2e")
win.resizable(False, False)

# Helper functions to create UI elements in a shorter and cleaner way
def label(text, size=11, bold=False, color="#eaeaea"):
    font = ("Arial", size, "bold") if bold else ("Arial", size)
    return tk.Label(win, text=text, bg="#1e1e2e", fg=color, font=font)

def entry_box():
    return tk.Entry(win, font=("Arial", 11), bg="#0d1b2a", fg="#eaeaea",
                    insertbackground="#eaeaea", relief="flat", bd=6,
                    highlightthickness=0)

def button(text, cmd, color):
    return tk.Button(win, text=text, command=cmd, bg=color, fg="#eaeaea",
                     font=("Arial", 11, "bold"), relief="flat",
                     cursor="hand2", pady=7)

def separator():
    tk.Frame(win, bg="#2a2a4a", height=1).pack(fill="x", padx=30, pady=8)

# ── Section 1: Enter employee ID and load their data ─────────────────────────────────────
label("Payroll Calculator", size=16, bold=True).pack(pady=(18, 10))
label("Employee ID:").pack()
id_entry = entry_box()
id_entry.pack(fill="x", padx=40, pady=3)
button("Load Employee", load_employee, "#533483").pack(fill="x", padx=40, pady=(6, 3))
button("Show All IDs",  show_all_ids,  "#1e6e4f").pack(fill="x", padx=40, pady=(0, 6))

name_lbl = label("Name : —", color="#8892a4")
name_lbl.pack()
info_lbl = label("Rate : —   Tax : —", color="#8892a4")
info_lbl.pack(pady=(0, 4))

separator()

# ── Section 2: Enter hours worked, bonus, and deductions ──────────────────────────────────
label("Hours Worked:").pack()
hours_entry = entry_box()
hours_entry.pack(fill="x", padx=40, pady=3)

label("Bonus (£):").pack()
bonus_entry = entry_box()
bonus_entry.pack(fill="x", padx=40, pady=3)

label("Deductions (£):").pack()
deduct_entry = entry_box()
deduct_entry.pack(fill="x", padx=40, pady=3)

button("Calculate", calculate, "#e94560").pack(fill="x", padx=40, pady=(10, 4))

separator()

# ── Section 3: Display results and generate invoice ────────────────────────────────────────
gross_lbl = label("Gross Salary :  —")
gross_lbl.pack()
tax_lbl = label("Tax Deducted :  —")
tax_lbl.pack()
net_lbl = label("Net Pay      :  —", size=15, bold=True, color="#22c55e")
net_lbl.pack(pady=6)

button("Generate Invoice", generate_invoice, "#533483").pack(fill="x", padx=40, pady=6)

# Create the invoice box inside the interface
invoice_frame = tk.Frame(win, bg="#1e1e2e")
invoice_frame.pack(fill="x", padx=40, pady=(4, 10))

scrollbar = tk.Scrollbar(invoice_frame)
scrollbar.pack(side="right", fill="y")

invoice_box = tk.Text(invoice_frame, height=13, font=("Courier", 9),
                      bg="white", fg="black", relief="flat",
                      yscrollcommand=scrollbar.set,
                      state="disabled", wrap="none")
invoice_box.pack(side="left", fill="x", expand=True)
scrollbar.config(command=invoice_box.yview)

# ── Run the application ─────────────────────────────────────────────────────────────────────
win.mainloop()