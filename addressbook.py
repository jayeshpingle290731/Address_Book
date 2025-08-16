"""
Enhanced Address Book Application with Modern UI
"""

import sqlite3
from sqlite3 import Error
import tkinter as tk
from tkinter import ttk, messagebox, font
import os
from functools import partial

class AddressBook:
    def __init__(self, root):
        # Initialize main window
        self.root = root
        self.root.title('Modern Address Book')
        self.root.geometry('800x600')
        self.root.resizable(True, True)
        self.root.configure(bg="#f0f0f0")
        
        # Variables
        self.Name = tk.StringVar()
        self.Number = tk.StringVar()
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self.update_search)
        self.contacts = []
        
        # Configure fonts and colors
        self.title_font = font.Font(family="Helvetica", size=16, weight="bold")
        self.label_font = font.Font(family="Helvetica", size=11)
        self.button_font = font.Font(family="Helvetica", size=10, weight="bold")
        
        # Colors
        self.primary_color = "#3498db"
        self.secondary_color = "#2980b9"
        self.accent_color = "#ecf0f1"
        self.text_color = "#2c3e50"
        
        # Database connection
        self.db_path = self.ensure_db_directory()
        self.conn = self.create_connection()
        
        # Create UI elements
        self.create_widgets()
        
        # Load contacts on startup
        self.load_contacts()

    def ensure_db_directory(self):
        """Ensure the directory for database exists"""
        directory = "./Address-Book"
        if not os.path.exists(directory):
            os.makedirs(directory)
        return os.path.join(directory, "addressbook.db")
    
    def create_connection(self):
        """Create a database connection"""
        conn = None
        try:
            conn = sqlite3.connect(self.db_path)
            
            # Create table if it doesn't exist
            sql_create_tasks_table = """CREATE TABLE IF NOT EXISTS tasks (
                                    id integer PRIMARY KEY,
                                    name text NOT NULL,
                                    status_id integer NOT NULL
                                );"""
            self.create_table(conn, sql_create_tasks_table)
            return conn
        except Error as e:
            messagebox.showerror("Database Error", f"Error: {e}")
        return conn

    def create_table(self, conn, create_table_sql):
        """Create a table from SQL statement"""
        try:
            c = conn.cursor()
            c.execute(create_table_sql)
        except Error as e:
            messagebox.showerror("Table Error", f"Error: {e}")
    
    def create_widgets(self):
        """Create all UI widgets"""
        # Create main frame
        self.main_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title Frame
        title_frame = tk.Frame(self.main_frame, bg="#f0f0f0")
        title_frame.pack(fill=tk.X, pady=10)
        
        title_label = tk.Label(
            title_frame, 
            text="ADDRESS BOOK", 
            font=self.title_font, 
            bg="#f0f0f0", 
            fg=self.primary_color
        )
        title_label.pack()
        
        # Content area with two frames side by side
        content_frame = tk.Frame(self.main_frame, bg="#f0f0f0")
        content_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Left frame for inputs and actions
        self.input_frame = tk.LabelFrame(
            content_frame, 
            text="Contact Details", 
            font=self.label_font, 
            bg="#f0f0f0", 
            fg=self.text_color
        )
        self.input_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        # Create form fields
        self.create_form_fields()
        self.create_action_buttons()
        
        # Right frame for contact list
        self.contacts_frame = tk.LabelFrame(
            content_frame, 
            text="Contacts", 
            font=self.label_font, 
            bg="#f0f0f0", 
            fg=self.text_color
        )
        self.contacts_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(10, 0))
        
        # Create contact list
        self.create_contacts_list()
        
        # Status bar
        self.status_bar = tk.Label(
            self.main_frame, 
            text="Ready", 
            bd=1, 
            relief=tk.SUNKEN, 
            anchor=tk.W, 
            bg=self.accent_color, 
            fg=self.text_color
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

    def create_form_fields(self):
        """Create input form fields"""
        form_frame = tk.Frame(self.input_frame, bg="#f0f0f0")
        form_frame.pack(fill=tk.X, padx=20, pady=20)
        
        # Name field
        name_frame = tk.Frame(form_frame, bg="#f0f0f0")
        name_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(
            name_frame, 
            text="Name:", 
            font=self.label_font, 
            width=10, 
            anchor='w', 
            bg="#f0f0f0", 
            fg=self.text_color
        ).pack(side=tk.LEFT)
        
        name_entry = tk.Entry(
            name_frame, 
            textvariable=self.Name, 
            font=self.label_font, 
            bd=2, 
            relief=tk.GROOVE
        )
        name_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Phone field
        phone_frame = tk.Frame(form_frame, bg="#f0f0f0")
        phone_frame.pack(fill=tk.X, pady=10)
        
        tk.Label(
            phone_frame, 
            text="Phone:", 
            font=self.label_font, 
            width=10, 
            anchor='w', 
            bg="#f0f0f0", 
            fg=self.text_color
        ).pack(side=tk.LEFT)
        
        phone_entry = tk.Entry(
            phone_frame, 
            textvariable=self.Number, 
            font=self.label_font, 
            bd=2, 
            relief=tk.GROOVE
        )
        phone_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)

    def create_action_buttons(self):
        """Create action buttons"""
        btn_frame = tk.Frame(self.input_frame, bg="#f0f0f0")
        btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Define button style
        button_style = {
            'font': self.button_font,
            'bg': self.primary_color,
            'fg': 'white',
            'activebackground': self.secondary_color,
            'activeforeground': 'white',
            'relief': tk.RAISED,
            'bd': 1,
            'padx': 15,
            'pady': 5
        }
        
        # Add button
        self.add_btn = tk.Button(
            btn_frame, 
            text="Add",
            command=self.add_contact,
            **button_style
        )
        self.add_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
        
        # Edit button
        self.edit_btn = tk.Button(
            btn_frame, 
            text="Update",
            command=self.update_contact,
            **button_style
        )
        self.edit_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
        
        # Delete button
        self.delete_btn = tk.Button(
            btn_frame, 
            text="Delete",
            command=self.delete_contact,
            **button_style
        )
        self.delete_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
        
        # Extra buttons
        extra_btn_frame = tk.Frame(self.input_frame, bg="#f0f0f0")
        extra_btn_frame.pack(fill=tk.X, padx=20, pady=10)
        
        # Reset button
        self.reset_btn = tk.Button(
            extra_btn_frame, 
            text="Reset",
            command=self.reset_fields,
            **button_style
        )
        self.reset_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
        
        # Exit button
        self.exit_btn = tk.Button(
            extra_btn_frame, 
            text="Exit",
            command=self.exit_app,
            **button_style
        )
        self.exit_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, pady=5)
    
    def create_contacts_list(self):
        """Create contacts list with search functionality"""
        # Search frame
        search_frame = tk.Frame(self.contacts_frame, bg="#f0f0f0")
        search_frame.pack(fill=tk.X, padx=10, pady=10)
        
        tk.Label(
            search_frame, 
            text="Search:", 
            font=self.label_font, 
            bg="#f0f0f0", 
            fg=self.text_color
        ).pack(side=tk.LEFT, padx=(0, 5))
        
        search_entry = tk.Entry(
            search_frame, 
            textvariable=self.search_var, 
            font=self.label_font, 
            width=20
        )
        search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        # Create Treeview for contacts
        treeview_frame = tk.Frame(self.contacts_frame)
        treeview_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(treeview_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Style for treeview
        style = ttk.Style()
        style.configure("Treeview", 
                        background="#ffffff",
                        foreground=self.text_color,
                        rowheight=25,
                        fieldbackground="#ffffff")
        style.map('Treeview', background=[('selected', self.primary_color)])
        
        # Create treeview
        self.tree = ttk.Treeview(
            treeview_frame,
            columns=("ID", "Name", "Phone"),
            show='headings',
            yscrollcommand=scrollbar.set
        )
        
        # Configure scrollbar
        scrollbar.config(command=self.tree.yview)
        
        # Define columns
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Phone", text="Phone")
        
        # Column widths
        self.tree.column("ID", width=50)
        self.tree.column("Name", width=150)
        self.tree.column("Phone", width=150)
        
        self.tree.pack(fill=tk.BOTH, expand=True)
        
        # Bind selection event
        self.tree.bind("<<TreeviewSelect>>", self.item_selected)

    def load_contacts(self):
        """Load all contacts from database"""
        try:
            cursor = self.conn.cursor()
            cursor.execute("SELECT * FROM tasks")
            rows = cursor.fetchall()
            
            # Clear the treeview
            self.tree.delete(*self.tree.get_children())
            
            # Store contacts
            self.contacts = rows
            
            # Populate treeview
            for row in rows:
                self.tree.insert("", tk.END, values=row)
                
            # Update status
            self.status_bar["text"] = f"Loaded {len(rows)} contacts"
        except Error as e:
            messagebox.showerror("Load Error", f"Error loading contacts: {e}")

    def update_search(self, *args):
        """Update the contacts list based on search text"""
        search_text = self.search_var.get().lower()
        
        # Clear the treeview
        self.tree.delete(*self.tree.get_children())
        
        # Repopulate with filtered results
        for contact in self.contacts:
            if search_text in str(contact[1]).lower() or search_text in str(contact[2]).lower():
                self.tree.insert("", tk.END, values=contact)

    def item_selected(self, event):
        """Handle selection of item in treeview"""
        selected_item = self.tree.selection()[0]
        values = self.tree.item(selected_item, 'values')
        
        # Update form fields with selected contact
        self.Name.set(values[1])
        self.Number.set(values[2])

    def validate_inputs(self):
        """Validate form inputs"""
        name = self.Name.get().strip()
        phone = self.Number.get().strip()
        
        if not name:
            messagebox.showwarning("Validation Error", "Name cannot be empty")
            return False
        
        if not phone:
            messagebox.showwarning("Validation Error", "Phone number cannot be empty")
            return False
        
        if not phone.isdigit() or len(phone) != 10:
            messagebox.showwarning("Validation Error", "Phone number should be 10 digits")
            return False
        
        return True

    def add_contact(self):
        """Add a new contact"""
        if not self.validate_inputs():
            return
        
        name = self.Name.get()
        phone = self.Number.get()
        
        # Check if name already exists
        for contact in self.contacts:
            if contact[1].lower() == name.lower():
                messagebox.showwarning("Duplicate", f"{name} already exists in contacts")
                return
        
        try:
            cursor = self.conn.cursor()
            cursor.execute("INSERT INTO tasks (name, status_id) VALUES (?, ?)", (name, phone))
            self.conn.commit()
            
            # Refresh contacts
            self.load_contacts()
            
            # Show success message
            messagebox.showinfo("Success", f"{name} has been added to contacts")
            
            # Reset fields
            self.reset_fields()
        except Error as e:
            messagebox.showerror("Add Error", f"Error adding contact: {e}")

    def update_contact(self):
        """Update an existing contact"""
        if not self.validate_inputs():
            return
        
        name = self.Name.get()
        phone = self.Number.get()
        
        # Check if name exists
        name_exists = False
        for contact in self.contacts:
            if contact[1].lower() == name.lower():
                name_exists = True
                break
        
        if not name_exists:
            messagebox.showwarning("Not Found", f"{name} was not found in contacts")
            return
        
        try:
            cursor = self.conn.cursor()
            cursor.execute("UPDATE tasks SET status_id = ? WHERE name = ?", (phone, name))
            self.conn.commit()
            
            # Refresh contacts
            self.load_contacts()
            
            # Show success message
            messagebox.showinfo("Success", f"{name}'s information has been updated")
        except Error as e:
            messagebox.showerror("Update Error", f"Error updating contact: {e}")

    def delete_contact(self):
        """Delete an existing contact"""
        name = self.Name.get()
        
        if not name:
            messagebox.showwarning("Input Error", "Please select a contact to delete")
            return
        
        # Check if name exists
        name_exists = False
        for contact in self.contacts:
            if contact[1].lower() == name.lower():
                name_exists = True
                break
        
        if not name_exists:
            messagebox.showwarning("Not Found", f"{name} was not found in contacts")
            return
        
        # Confirm deletion
        if messagebox.askyesno("Confirm", f"Are you sure you want to delete {name}?"):
            try:
                cursor = self.conn.cursor()
                cursor.execute("DELETE FROM tasks WHERE name = ?", (name,))
                self.conn.commit()
                
                # Refresh contacts
                self.load_contacts()
                
                # Show success message
                messagebox.showinfo("Success", f"{name} has been deleted from contacts")
                
                # Reset fields
                self.reset_fields()
            except Error as e:
                messagebox.showerror("Delete Error", f"Error deleting contact: {e}")

    def reset_fields(self):
        """Reset all form fields"""
        self.Name.set("")
        self.Number.set("")

    def exit_app(self):
        """Exit the application"""
        if messagebox.askyesno("Exit", "Are you sure you want to exit?"):
            if self.conn:
                self.conn.close()
            self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = AddressBook(root)
    root.mainloop()