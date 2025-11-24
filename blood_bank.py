#ALAM GAZALA PARVEEN F072 
#PYTHON ADVANCED PROJECT
#SEM-2
 
# ----------------------------BLOOD BANK MANAGEMENT SYSTEM------------------------------

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# Database Setup------------------------------------------------------
conn = sqlite3.connect("blood_bank.db")
cursor = conn.cursor()
cursor.execute("DROP TABLE IF EXISTS donors")
cursor.execute("""
CREATE TABLE IF NOT EXISTS donors (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    blood_group TEXT NOT NULL,
    phone_no TEXT NOT NULL,
    age INTEGER NOT NULL,
    gender TEXT NOT NULL,
    weight INTEGER NOT NULL,
    city TEXT NOT NULL
)
""")
conn.commit()

# Function to Validate Inputs-----------------------------------------------------
def validate_inputs(phone_no, age, weight, blood_group, gender):
    if blood_group == "Select" or gender == "Select":
        raise ValueError("Please select a valid blood group and gender.")

    if not phone_no.isdigit() or len(phone_no) != 10:
        raise ValueError("Phone number must be a 10-digit number.")
    try:
        age = int(age)
        if age <= 0:
            raise ValueError("Age must be a positive number.")
    except ValueError:
        raise ValueError("Age must be a valid number.")
    try:
        weight = int(weight)
        if weight <= 0:
            raise ValueError("Weight must be a positive number.")
    except ValueError:
        raise ValueError("Weight must be a valid number.")

# Function to Add Donor-------------------------------------------------------------
def add_donor():
    try:
        name = name_entry.get().strip()
        blood_group = blood_group_var.get()
        phone_no = phone_no_entry.get().strip()
        age = age_entry.get().strip()
        gender = gender_var.get()
        weight = weight_entry.get().strip()
        city = city_entry.get().strip()
        
        if not name or blood_group == "Select" or not phone_no or not age or not gender or not weight or not city:
            raise ValueError("All fields are required!")
        
        validate_inputs(phone_no, age, weight, blood_group, gender)
        
        cursor.execute("INSERT INTO donors (name, blood_group, phone_no, age, gender, weight, city) VALUES (?, ?, ?, ?, ?, ?, ?)",
                       (name, blood_group, phone_no, age, gender, weight, city))
        conn.commit()
        
        messagebox.showinfo("Success", "Donor added successfully!")
        clear_fields()
        display_donors()
    except ValueError as e:
        messagebox.showwarning("Input Error", str(e))
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

# Function to Update Donor Details---------------------------------------------------------
def update_donor():
    try:
        selected = donor_table.focus()
        if not selected:
            raise ValueError("Please select a donor to update.")

        donor_id = donor_table.item(selected)["values"][0]
        name = name_entry.get().strip()
        blood_group = blood_group_var.get()
        phone_no = phone_no_entry.get().strip()
        age = age_entry.get().strip()
        gender = gender_var.get()
        weight = weight_entry.get().strip()
        city = city_entry.get().strip()

        if not name or blood_group == "Select" or not phone_no or not age or not gender or not weight or not city:
            raise ValueError("All fields are required!")
        
        validate_inputs(phone_no, age, weight, blood_group, gender)
        
        cursor.execute("UPDATE donors SET name=?, blood_group=?, phone_no=?, age=?, gender=?, weight=?, city=? WHERE id=?",
                       (name, blood_group, phone_no, age, gender, weight, city, donor_id))
        conn.commit()
        
        messagebox.showinfo("Success", "Donor details updated successfully!")
        clear_fields()
        display_donors()
    except ValueError as e:
        messagebox.showwarning("Input Error", str(e))
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

# Function to Delete Donor----------------------------------------------------
def delete_donor():
    try:
        selected = donor_table.focus()
        if not selected:
            messagebox.showwarning("Selection Error", "Please select a donor to delete.")
            return
        
        donor_id = donor_table.item(selected)["values"][0]
        cursor.execute("DELETE FROM donors WHERE id=?", (donor_id,))
        conn.commit()
        
        messagebox.showinfo("Deleted", "Donor record deleted successfully!")
        display_donors()
    except ValueError as e:
        messagebox.showwarning("Selection Error", str(e))
    except Exception as e:
        messagebox.showerror("Database Error", str(e))

# Function to Search Donors by Blood Group-------------------------------------------------
def search_donors():
    try:
        blood_group = blood_group_var.get()
        if blood_group == "Select":
            raise ValueError("Please select a blood group to search.")
        
        for row in donor_table.get_children():
            donor_table.delete(row)
        
        cursor.execute("SELECT * FROM donors WHERE blood_group=?", (blood_group,))
        for row in cursor.fetchall():
            donor_table.insert("", tk.END, values=row)
    except ValueError as e:
        messagebox.showwarning("Search Error", str(e))
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"Database issue: {str(e)}")
    except Exception as e:
        messagebox.showerror("Unexpected Error", str(e))

# Function to Display All Donors-----------------------------------------
def display_donors():
    for row in donor_table.get_children():
        donor_table.delete(row)
    
    cursor.execute("SELECT * FROM donors")
    donors = cursor.fetchall()
    for donor in donors:
        donor_table.insert("", tk.END, values=donor)

# Function to Clear Input Fields-----------------------------------
def clear_fields():
    name_entry.delete(0, tk.END)
    phone_no_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    weight_entry.delete(0, tk.END)
    city_entry.delete(0, tk.END)
    blood_group_var.set("Select")
    gender_var.set("Select")

# GUI Setup---------------------------------------------
root = tk.Tk()
root.title("Blood Bank Management System")
root.geometry("750x500")  # Proper size for visibility
root.configure(bg="#ADD8E6")  # Light Blue Background
root.resizable(True, True)  # Allows maximizing

# Title Label------------------------------------------------------
tk.Label(root, text="Blood Bank Management System", font=("Times New Roman", 28, "bold"), bg="#ADD8E6").pack(pady=10)
# Form Frame--------------------------
form_frame = tk.Frame(root, bg="#ADD8E6")
form_frame.pack(pady=5)
#Inputs--------------------------------------
tk.Label(form_frame, text="Name:", bg="#ADD8E6", font=("Arial", 14)).grid(row=0, column=0, padx=10, pady=5, sticky="w")
name_entry = tk.Entry(form_frame, font=("Arial", 14), width=25)
name_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Blood Group:", bg="#ADD8E6", font=("Arial", 14)).grid(row=1, column=0, padx=10, pady=5, sticky="w")
blood_group_var = tk.StringVar()
blood_group_menu = ttk.Combobox(form_frame, textvariable=blood_group_var, values=["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"], font=("Arial", 14), width=23)
blood_group_menu.grid(row=1, column=1, padx=10, pady=5)
blood_group_menu.set("Select")

tk.Label(form_frame, text="Phone No:", bg="#ADD8E6", 
         font=("Arial", 14)).grid(row=2, column=0, padx=10, pady=5, sticky="w")
phone_no_entry = tk.Entry(form_frame, font=("Arial", 14), width=25)
phone_no_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Age:", bg="#ADD8E6", font=("Arial", 14)).grid(row=3, column=0, padx=10, pady=5, sticky="w")
age_entry = tk.Spinbox(form_frame, from_=18, to=100, 
                       font=("Arial", 14),
                        width=23)
age_entry.grid(row=3, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Gender:", bg="#ADD8E6", font=("Arial", 14)).grid(row=4, column=0, padx=10, pady=5, sticky="w")
gender_var = tk.StringVar()
gender_combobox = ttk.Combobox(form_frame, textvariable=gender_var, values=["Male", "Female", "Other"], font=("Arial", 14), 
                               width=23, state="readonly")
gender_combobox.grid(row=4, column=1, padx=10, pady=5)
gender_combobox.set("Select")

tk.Label(form_frame, text="Weight:", bg="#ADD8E6",
          font=("Arial", 14)).grid(row=5, column=0, padx=10, pady=5, sticky="w")
weight_entry = tk.Entry(form_frame, 
                        font=("Arial", 14), width=25)
weight_entry.grid(row=5, column=1, padx=10, pady=5)

tk.Label(form_frame, text="City:",  
         bg="#ADD8E6", 
         font=("Arial", 14)).grid(row=6, column=0, padx=10, pady=5, sticky="w")
city_entry = tk.Entry(form_frame, 
                      font=("Arial", 14), width=25)
city_entry.grid(row=6, column=1, padx=10, pady=5)

# Buttons------------------------------------------------------------------------------------------
button_frame = tk.Frame(root, bg="#ADD8E6")
button_frame.pack(pady=10)
btn_font = ("Arial", 14)

tk.Button(button_frame, text="Add Donor", command=add_donor, bg="white", font=btn_font, width=15).grid(row=0, column=0, padx=5, pady=5)
tk.Button(button_frame, text="Update Donor", command=update_donor, bg="white", font=btn_font, width=15).grid(row=0, column=1, padx=5, pady=5)
tk.Button(button_frame, text="Delete Donor", command=delete_donor, bg="white", font=btn_font, width=15).grid(row=0, column=2, padx=5, pady=5)
tk.Button(button_frame, text="Search", command=search_donors, bg="white", font=btn_font, width=15).grid(row=1, column=0, padx=5, pady=5)
tk.Button(button_frame, text="Show All", command=display_donors, bg="white", font=btn_font, width=15).grid(row=1, column=1, padx=5, pady=5)
tk.Button(button_frame, text="Clear", command=clear_fields, bg="white", font=btn_font, width=15).grid(row=1, column=2, padx=5, pady=5)

# Table Frame-----------------------------------------------------------------------------
table_frame = tk.Frame(root)
table_frame.pack(pady=10)

donor_table = ttk.Treeview(table_frame, columns=("ID", "Name", "Blood Group", "Phone No", "Age", "Gender", "Weight", "City"), show="headings", height=8)
donor_table.heading("ID", text="ID")
donor_table.heading("Name", text="Name")
donor_table.heading("Blood Group", text="Blood Group")
donor_table.heading("Phone No", text="Phone No")
donor_table.heading("Age", text="Age")
donor_table.heading("Gender", text="Gender")
donor_table.heading("Weight", text="Weight")
donor_table.heading("City", text="City")
donor_table.pack()

# Load donors on start-----------------------------------
display_donors()

root.mainloop()

#---------FINISH------------