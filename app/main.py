"""BCS306 Project 1 - procedural Tkinter GUI.
NEXUS visual design adapted from the group ZIP; official database unchanged.
"""
import tkinter as tk
from tkinter import messagebox
import mysql.connector

DATABASE = "UniversityProject1DB"
NAV = "#101A2E"
BLUE = "#2563EB"
CYAN = "#38BDF8"
BG = "#F3F6FC"
WHITE = "#FFFFFF"
INK = "#17263D"
MUTED = "#667992"
BORDER = "#DBE4F0"

connection = None
role = ""
window = tk.Tk()
window.title("NEXUS | University Academic Records")
window.geometry("1280x780")
window.minsize(1000, 650)
window.configure(bg=BG)
window.option_add("*Font", "{Segoe UI} 10")
window.option_add("*Button.background", BLUE)
window.option_add("*Button.foreground", WHITE)
window.option_add("*Button.activeBackground", NAV)
window.option_add("*Button.activeForeground", WHITE)
window.option_add("*Button.relief", "flat")
window.option_add("*Button.borderWidth", 0)
window.option_add("*Button.padX", 12)
window.option_add("*Button.padY", 7)


def clear_window():
    for widget in window.winfo_children():
        widget.destroy()


def nav_button(parent, title, command):
    tk.Button(parent, text=title, command=command, anchor="w",
              bg=NAV, fg=WHITE, activebackground="#1C2A43",
              padx=14, pady=9).pack(fill="x", padx=8, pady=2)


def workspace(title):
    clear_window()
    sidebar = tk.Frame(window, bg=NAV, width=222)
    sidebar.pack(side="left", fill="y")
    sidebar.pack_propagate(False)
    tk.Label(sidebar, text="N / NEXUS", bg=NAV, fg=CYAN,
             font=("Segoe UI", 18, "bold")).pack(anchor="w", padx=18, pady=(22, 2))
    tk.Label(sidebar, text="UNIVERSITY MANAGEMENT", bg=NAV, fg="#ADBED5",
             font=("Segoe UI", 9)).pack(anchor="w", padx=18, pady=(0, 20))
    nav_button(sidebar, "Dashboard", home)
    nav_button(sidebar, "Section capacity", capacity_screen)
    nav_button(sidebar, "Registration search", registrations_screen)
    if role != "p1_report":
        nav_button(sidebar, "Student maintenance", students_screen)
        nav_button(sidebar, "Telephone numbers", phone_screen)
        nav_button(sidebar, "Registration operations", registration_operations)
    if role == "p1_registrar":
        nav_button(sidebar, "Sections and meetings", sections_screen)
        nav_button(sidebar, "Academic results", marks_screen)
        nav_button(sidebar, "Audit history", audit_screen)
    if role == "p1_registrar" or role == "p1_report":
        nav_button(sidebar, "Performance report", report_screen)
    tk.Label(sidebar, text="SIGNED IN AS\n" + role, bg=NAV, fg="#ADBED5",
             justify="left").pack(side="bottom", anchor="w", padx=18, pady=18)
    area = tk.Frame(window, bg=BG)
    area.pack(side="left", fill="both", expand=True)
    top = tk.Frame(area, bg=WHITE, padx=18, pady=12)
    top.pack(fill="x")
    tk.Label(top, text=title, bg=WHITE, fg=INK, font=("Segoe UI", 17, "bold"),
             wraplength=600, justify="left").pack(side="left")
    tk.Button(top, text="Log out", command=log_out).pack(side="right")
    content = tk.Frame(area, bg=BG, padx=18, pady=12)
    content.pack(fill="both", expand=True)
    return content

def query(sql, values=()):
    cursor = connection.cursor()
    try:
        cursor.execute(sql, values)
        columns = cursor.column_names
        rows = cursor.fetchall()
        connection.commit()
        return columns, rows
    except mysql.connector.Error:
        connection.rollback()
        raise
    finally:
        cursor.close()


def execute(sql, values=()):
    cursor = connection.cursor()
    try:
        cursor.execute(sql, values)
        affected = cursor.rowcount
        connection.commit()
        return affected
    except mysql.connector.Error:
        connection.rollback()
        raise
    finally:
        cursor.close()


def procedure(name, values):
    cursor = connection.cursor()
    try:
        cursor.callproc(name, values)
        results = []
        columns = []
        for result in cursor.stored_results():
            columns = result.column_names
            results = result.fetchall()
        connection.commit()
        return columns, results
    except mysql.connector.Error:
        connection.rollback()
        raise
    finally:
        cursor.close()


def alert_action(function, refresh=None):
    try:
        function()
        messagebox.showinfo("Success", "MySQL accepted the operation.")
        if refresh is not None:
            refresh()
    except (ValueError, mysql.connector.Error) as error:
        messagebox.showerror("Database error", str(error))


def display(text_box, sql, values=()):
    try:
        columns, rows = query(sql, values)
        show_rows(text_box, columns, rows)
    except mysql.connector.Error as error:
        messagebox.showerror("Query failed", str(error))


def student_id(entry):
    try:
        return int(entry.get())
    except ValueError:
        messagebox.showerror("Invalid StudentID", "Enter a numeric StudentID.")
        return None


def show_rows(text_box, columns, rows):
    text_box.config(state="normal")
    text_box.delete("1.0", tk.END)
    widths = []
    for column in columns:
        widths.append(len(column))
    for row in rows:
        for index in range(len(columns)):
            value = str(row[index]) if row[index] is not None else "NULL"
            if len(value) > widths[index]:
                widths[index] = len(value)
    header = ""
    for index in range(len(columns)):
        header += columns[index].ljust(widths[index] + 2)
    text_box.insert(tk.END, header + "\n", "heading")
    text_box.insert(tk.END, "-" * len(header) + "\n", "heading")
    for row in rows:
        line = ""
        for index in range(len(columns)):
            value = str(row[index]) if row[index] is not None else "NULL"
            line += value.ljust(widths[index] + 2)
        text_box.insert(tk.END, line + "\n")
    if not rows:
        text_box.insert(tk.END, "No rows returned.\n")
    text_box.insert(tk.END, "\nRows returned: " + str(len(rows)))
    text_box.config(state="disabled")


def screen(title, names):
    content = workspace(title)
    inputs = {}
    if names:
        form = tk.Frame(content, bg=WHITE, padx=12, pady=10,
                        highlightbackground=BORDER, highlightthickness=1)
        form.pack(fill="x", pady=(0, 10))
        for index in range(len(names)):
            field = names[index]
            if index % 3 == 0:
                row = tk.Frame(form, bg=WHITE)
                row.pack(fill="x")
            cell = tk.Frame(row, bg=WHITE)
            cell.pack(side="left", fill="x", expand=True, padx=6, pady=4)
            tk.Label(cell, text=field, bg=WHITE, fg=MUTED, anchor="w").pack(fill="x")
            entry = tk.Entry(cell, width=16, relief="solid", bd=1)
            entry.pack(fill="x", ipady=3)
            inputs[field] = entry
    action_bar = tk.Frame(content, bg=BG)
    action_bar.pack(fill="x", pady=(0, 8))
    panel = tk.Frame(content, bg=WHITE, highlightbackground=BORDER, highlightthickness=1)
    panel.pack(fill="both", expand=True)
    vertical = tk.Scrollbar(panel)
    vertical.pack(side="right", fill="y")
    horizontal = tk.Scrollbar(panel, orient="horizontal")
    horizontal.pack(side="bottom", fill="x")
    result_box = tk.Text(panel, height=8, width=40, wrap="none",
                         font=("Consolas", 10), bg=WHITE, fg=INK, relief="flat",
                         padx=10, pady=10, xscrollcommand=horizontal.set,
                         yscrollcommand=vertical.set)
    result_box.pack(side="left", fill="both", expand=True)
    vertical.config(command=result_box.yview)
    horizontal.config(command=result_box.xview)
    result_box.tag_configure("heading", foreground=NAV, background="#EAF1FF")
    result_box.config(state="disabled")
    return inputs, action_bar, result_box

def show_login():
    clear_window()
    left = tk.Frame(window, bg=NAV, width=410)
    left.pack(side="left", fill="y")
    left.pack_propagate(False)
    tk.Label(left, text="N / NEXUS", bg=NAV, fg=CYAN,
             font=("Segoe UI", 20, "bold")).pack(anchor="w", padx=34, pady=(70, 45))
    tk.Label(left, text="One system.\nEvery academic\nrecord.", bg=NAV, fg=WHITE,
             font=("Segoe UI", 29, "bold"), justify="left").pack(anchor="w", padx=34)
    tk.Label(left, text="Student records, registration, marks\nand reporting in one workspace.",
             bg=NAV, fg="#ADBED5", justify="left").pack(anchor="w", padx=34, pady=24)
    tk.Label(left, text="BCS306  |  UNIVERSITY PROJECT", bg=NAV, fg="#ADBED5").pack(
        side="bottom", anchor="w", padx=34, pady=30)
    right = tk.Frame(window, bg=BG)
    right.pack(side="left", fill="both", expand=True)
    form = tk.Frame(right, bg=WHITE, padx=35, pady=30,
                    highlightbackground=BORDER, highlightthickness=1)
    form.pack(expand=True, padx=24, pady=24)
    tk.Label(form, text="Welcome back", bg=WHITE, fg=INK,
             font=("Segoe UI", 24, "bold")).pack(anchor="w")
    tk.Label(form, text="Sign in with your assigned MySQL account.",
             bg=WHITE, fg=MUTED).pack(anchor="w", pady=(4, 22))
    tk.Label(form, text="Database host", bg=WHITE).pack(anchor="w")
    host = tk.Entry(form, width=36)
    host.insert(0, "localhost")
    host.pack(fill="x", ipady=5, pady=(3, 13))
    tk.Label(form, text="MySQL username", bg=WHITE).pack(anchor="w")
    username = tk.Entry(form, width=36)
    username.insert(0, "p1_officer")
    username.pack(fill="x", ipady=5, pady=(3, 13))
    tk.Label(form, text="Password", bg=WHITE).pack(anchor="w")
    password = tk.Entry(form, show="*", width=36)
    password.pack(fill="x", ipady=5, pady=(3, 18))

    def login():
        global connection, role
        user = username.get().strip()
        if user not in ("p1_registrar", "p1_officer", "p1_report"):
            messagebox.showerror("Login error", "Choose one of the three official project accounts.")
            return
        try:
            connection = mysql.connector.connect(
                host=host.get().strip(), user=user,
                password=password.get(), database=DATABASE
            )
            role = user
            home()
        except mysql.connector.Error as error:
            messagebox.showerror("Login failed", str(error))

    tk.Button(form, text="Sign in to dashboard", command=login).pack(fill="x")
    tk.Label(form, text="Access is enforced by MySQL privileges.", bg=WHITE,
             fg=MUTED).pack(anchor="w", pady=(16, 0))
    password.focus_set()

def log_out():
    global connection, role
    if connection is not None and connection.is_connected():
        connection.close()
    connection = None
    role = ""
    show_login()


def home():
    content = workspace("Academic overview")
    tk.Label(content, text="Live database summary", bg=BG, fg=MUTED).pack(anchor="w")
    try:
        columns, rows = query("""SELECT COUNT(*), SUM(ActiveEnrollment), SUM(RemainingSeats)
                                  FROM v_SectionCapacity""")
        totals = rows[0]
        columns, rows = query("SELECT COUNT(*) FROM v_RegistrationDetails")
        labels = ("Course sections", "Active enrollments", "Available seats", "Registrations")
        values = (totals[0], totals[1], totals[2], rows[0][0])
        cards = tk.Frame(content, bg=BG)
        cards.pack(fill="x", pady=15)
        for index in range(len(labels)):
            card = tk.Frame(cards, bg=WHITE, padx=12, pady=15,
                            highlightbackground=BORDER, highlightthickness=1)
            card.pack(side="left", fill="both", expand=True, padx=4)
            tk.Label(card, text=labels[index], bg=WHITE, fg=MUTED).pack(anchor="w")
            value = values[index] if values[index] is not None else 0
            tk.Label(card, text=str(value), bg=WHITE, fg=NAV,
                     font=("Segoe UI", 26, "bold")).pack(anchor="w")
    except mysql.connector.Error as error:
        tk.Label(content, text="Dashboard data unavailable: " + str(error),
                 bg=BG, fg="#B91C1C", wraplength=650).pack(anchor="w")
    quick = tk.Frame(content, bg=WHITE, padx=20, pady=20,
                     highlightbackground=BORDER, highlightthickness=1)
    quick.pack(fill="x", pady=8)
    tk.Label(quick, text="Quick access", bg=WHITE,
             font=("Segoe UI", 16, "bold")).pack(anchor="w")
    tk.Label(quick, text="Choose an authorized workspace from the sidebar.",
             bg=WHITE, fg=MUTED).pack(anchor="w", pady=(5, 15))
    shortcuts = tk.Frame(quick, bg=WHITE)
    shortcuts.pack(fill="x")
    tk.Button(shortcuts, text="Browse sections", command=capacity_screen).pack(side="left", padx=4)
    tk.Button(shortcuts, text="Find registrations", command=registrations_screen).pack(side="left", padx=4)
    more = tk.Frame(quick, bg=WHITE)
    more.pack(fill="x", pady=(8, 0))
    if role != "p1_report":
        tk.Button(more, text="Manage students", command=students_screen).pack(side="left", padx=4)
    if role == "p1_registrar" or role == "p1_report":
        tk.Button(more, text="Performance report", command=report_screen).pack(side="left", padx=4)
    tk.Button(content, text="Refresh dashboard", command=home).pack(anchor="w", pady=10)

def students_screen():
    fields = ("StudentID", "FirstName", "MiddleName", "FamilyName",
              "DateOfBirth", "Email", "AdmissionYear", "StudentStatus",
              "DeptCode", "AdvisorID", "Street", "City", "Emirate", "PostalCode")
    entries, bar, output = screen("Student Maintenance", fields)
    entries["StudentStatus"].insert(0, "Active")
    def add():
        values = (
            int(entries["StudentID"].get()), entries["FirstName"].get(),
            entries["MiddleName"].get() or None, entries["FamilyName"].get(),
            entries["DateOfBirth"].get(), entries["Email"].get(),
            int(entries["AdmissionYear"].get()), entries["StudentStatus"].get(),
            entries["DeptCode"].get(), int(entries["AdvisorID"].get()) if entries["AdvisorID"].get() else None,
            entries["Street"].get() or None, entries["City"].get() or None,
            entries["Emirate"].get() or None, entries["PostalCode"].get() or None
        )
        execute("""INSERT INTO Student
            (StudentID,FirstName,MiddleName,FamilyName,DateOfBirth,Email,
             AdmissionYear,StudentStatus,DeptCode,AdvisorID,Street,City,Emirate,PostalCode)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""", values)
    def update():
        execute("""UPDATE Student SET FirstName=%s,MiddleName=%s,FamilyName=%s,
           DateOfBirth=%s,Email=%s,AdmissionYear=%s,StudentStatus=%s,
           DeptCode=%s,AdvisorID=%s,Street=%s,City=%s,Emirate=%s,PostalCode=%s WHERE StudentID=%s""",
           (entries["FirstName"].get(), entries["MiddleName"].get() or None,
            entries["FamilyName"].get(), entries["DateOfBirth"].get(),
            entries["Email"].get(), int(entries["AdmissionYear"].get()),
            entries["StudentStatus"].get(), entries["DeptCode"].get(),
            int(entries["AdvisorID"].get()) if entries["AdvisorID"].get() else None,
            entries["Street"].get() or None, entries["City"].get() or None,
            entries["Emirate"].get() or None, entries["PostalCode"].get() or None,
            int(entries["StudentID"].get())))
    def search():
        value = entries["StudentID"].get().strip()
        if value:
            identifier = student_id(entries["StudentID"])
            if identifier is not None:
                display(output, "SELECT * FROM Student WHERE StudentID=%s", (identifier,))
        else:
            display(output, "SELECT * FROM Student ORDER BY StudentID")
    def load():
        identifier = student_id(entries["StudentID"])
        if identifier is None:
            return
        try:
            columns, rows = query("""SELECT StudentID,FirstName,MiddleName,FamilyName,
                DateOfBirth,Email,AdmissionYear,StudentStatus,DeptCode,AdvisorID,
                Street,City,Emirate,PostalCode FROM Student WHERE StudentID=%s""", (identifier,))
            show_rows(output, columns, rows)
            if not rows:
                messagebox.showwarning("Not found", "Student does not exist.")
                return
            for index in range(len(fields)):
                entry = entries[fields[index]]
                entry.delete(0, tk.END)
                if rows[0][index] is not None:
                    entry.insert(0, str(rows[0][index]))
        except mysql.connector.Error as error:
            messagebox.showerror("Load failed", str(error))
    def delete_student():
        count = execute("DELETE FROM Student WHERE StudentID=%s", (int(entries["StudentID"].get()),))
        if count == 0:
            raise ValueError("Student not found.")
    def delete():
        if messagebox.askyesno("Confirm", "Delete this student?"):
            alert_action(delete_student, search)
    def add_student_click():
        alert_action(add, search)
    def update_student_click():
        alert_action(update, search)
    tk.Button(bar, text="Show / Search", command=search).pack(side="left", padx=4)
    tk.Button(bar, text="Load for editing", command=load).pack(side="left", padx=4)
    tk.Button(bar, text="Add", command=add_student_click).pack(side="left", padx=4)
    tk.Button(bar, text="Update", command=update_student_click).pack(side="left", padx=4)
    if role == "p1_registrar":
        tk.Button(bar, text="Delete", command=delete).pack(side="left", padx=4)
    search()

def phone_screen():
    entries, bar, output = screen("Student Telephone Numbers", ("StudentID", "PhoneNumber"))
    def show():
        identifier = student_id(entries["StudentID"])
        if identifier is not None:
            display(output, "SELECT * FROM StudentPhone WHERE StudentID=%s", (identifier,))
    def add():
        execute("INSERT INTO StudentPhone (StudentID,PhoneNumber) VALUES (%s,%s)",
                (int(entries["StudentID"].get()), entries["PhoneNumber"].get()))
    def delete():
        execute("DELETE FROM StudentPhone WHERE StudentID=%s AND PhoneNumber=%s",
                (int(entries["StudentID"].get()), entries["PhoneNumber"].get()))
    def add_click():
        alert_action(add, show)
    def delete_click():
        alert_action(delete, show)
    tk.Button(bar, text="Show Phones", command=show).pack(side="left", padx=4)
    tk.Button(bar, text="Add Phone", command=add_click).pack(side="left", padx=4)
    tk.Button(bar, text="Delete Phone", command=delete_click).pack(side="left", padx=4)


def capacity_screen():
    entries, bar, output = screen("Section Capacity", ())
    def show():
        display(output, "SELECT * FROM v_SectionCapacity ORDER BY CourseCode,SectionNo")
    tk.Button(bar, text="Refresh", command=show).pack()
    show()


def registrations_screen():
    entries, bar, output = screen("Registration Search", ("StudentID",))
    def show():
        value = entries["StudentID"].get().strip()
        if value:
            identifier = student_id(entries["StudentID"])
            if identifier is not None:
                display(output, "SELECT * FROM v_RegistrationDetails WHERE StudentID=%s ORDER BY RegistrationID", (identifier,))
        else:
            display(output, "SELECT * FROM v_RegistrationDetails ORDER BY RegistrationID")
    tk.Button(bar, text="Show Registrations", command=show).pack()
    show()


def registration_operations():
    names = ("RegistrationID", "StudentID", "CourseCode", "SectionNo", "Semester", "AcademicYear", "NewStatus")
    entries, bar, output = screen("Register Student / Change Status", names)
    entries["Semester"].insert(0, "Fall")
    entries["AcademicYear"].insert(0, "2026")
    entries["NewStatus"].insert(0, "Dropped")
    def register():
        procedure("RegisterStudent", [
            int(entries["StudentID"].get()), entries["CourseCode"].get(),
            entries["SectionNo"].get(), entries["Semester"].get(),
            int(entries["AcademicYear"].get())])
    def status():
        procedure("ChangeRegistrationStatus", [
            int(entries["RegistrationID"].get()), entries["NewStatus"].get()])
    def delete():
        execute("DELETE FROM Registration WHERE RegistrationID=%s",
                (int(entries["RegistrationID"].get()),))
    def add_click():
        alert_action(register, show)
    def status_click():
        alert_action(status, show)
    def delete_click():
        if messagebox.askyesno("Confirm", "Delete registration and retain its audit history?"):
            alert_action(delete, show)
    def show():
        display(output, "SELECT * FROM v_RegistrationDetails ORDER BY RegistrationID")
    tk.Button(bar, text="Register", command=add_click).pack(side="left", padx=4)
    tk.Button(bar, text="Change Status", command=status_click).pack(side="left", padx=4)
    if role == "p1_registrar":
        tk.Button(bar, text="Delete", command=delete_click).pack(side="left", padx=4)
    tk.Button(bar, text="Refresh", command=show).pack(side="left", padx=4)
    show()


def sections_screen():
    names = ("CourseCode", "SectionNo", "Semester", "AcademicYear", "MaximumCapacity",
             "Classroom", "DeliveryMode", "InstructorID", "MeetingNo",
             "DayOfWeek", "StartTime", "EndTime", "Room")
    entries, bar, output = screen("Sections and Meeting Management", names)
    entries["Semester"].insert(0, "Fall")
    entries["AcademicYear"].insert(0, "2026")
    entries["DeliveryMode"].insert(0, "On-campus")
    def add_section():
        execute("""INSERT INTO Section
           (CourseCode,SectionNo,Semester,AcademicYear,MaximumCapacity,Classroom,DeliveryMode,InstructorID)
           VALUES (%s,%s,%s,%s,%s,%s,%s,%s)""",
           (entries["CourseCode"].get(),entries["SectionNo"].get(),
            entries["Semester"].get(),int(entries["AcademicYear"].get()),
            int(entries["MaximumCapacity"].get()),entries["Classroom"].get(),
            entries["DeliveryMode"].get(),int(entries["InstructorID"].get())))
    def add_meeting():
        execute("""INSERT INTO SectionMeeting
          (CourseCode,SectionNo,Semester,AcademicYear,MeetingNo,DayOfWeek,StartTime,EndTime,Room)
          VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
          (entries["CourseCode"].get(),entries["SectionNo"].get(),
           entries["Semester"].get(),int(entries["AcademicYear"].get()),
           int(entries["MeetingNo"].get()),entries["DayOfWeek"].get(),
           entries["StartTime"].get(),entries["EndTime"].get(),entries["Room"].get()))
    def add_click():
        alert_action(add_section, show)
    def meeting_click():
        alert_action(add_meeting, show_meetings)
    def show():
        display(output, "SELECT * FROM Section ORDER BY AcademicYear,CourseCode,SectionNo")
    def show_meetings():
        display(output, "SELECT * FROM SectionMeeting ORDER BY CourseCode,SectionNo,MeetingNo")
    tk.Button(bar, text="Show Meetings", command=show_meetings).pack(side="left", padx=4)
    tk.Button(bar, text="Create Section", command=add_click).pack(side="left", padx=4)
    tk.Button(bar, text="Add Meeting", command=meeting_click).pack(side="left", padx=4)
    tk.Button(bar, text="Refresh", command=show).pack(side="left", padx=4)
    show()


def marks_screen():
    entries, bar, output = screen("Academic Results (Registrar only)", ("RegistrationID", "FinalMark"))
    def change_mark():
        procedure("SetFinalMark", [int(entries["RegistrationID"].get()),
                                    float(entries["FinalMark"].get())])
    def complete():
        procedure("CompleteRegistration", [int(entries["RegistrationID"].get()),
                                            float(entries["FinalMark"].get())])
    def mark_click():
        alert_action(change_mark, show)
    def complete_click():
        alert_action(complete, show)
    def show():
        display(output, "SELECT * FROM v_RegistrationDetails ORDER BY RegistrationID")
    tk.Button(bar, text="Set / Correct Mark", command=mark_click).pack(side="left", padx=4)
    tk.Button(bar, text="Complete Registration", command=complete_click).pack(side="left", padx=4)
    tk.Button(bar, text="Refresh", command=show).pack(side="left", padx=4)
    show()


def audit_screen():
    entries, bar, output = screen("Registration Audit History", ())
    def show():
        display(output, "SELECT * FROM RegistrationAudit ORDER BY AuditID DESC LIMIT 100")
    tk.Button(bar, text="Refresh Audit", command=show).pack()
    show()


def report_screen():
    entries, bar, output = screen("Academic Section Performance and Capacity Report",
                                  ("Semester", "AcademicYear"))
    entries["Semester"].insert(0, "Fall")
    entries["AcademicYear"].insert(0, "2026")
    def run():
        try:
            columns, rows = procedure("GetSectionPerformanceReport",
                                       [entries["Semester"].get(),
                                        int(entries["AcademicYear"].get())])
            show_rows(output, columns, rows)
        except (ValueError, mysql.connector.Error) as error:
            messagebox.showerror("Report failed", str(error))
    tk.Button(bar, text="Generate Report", command=run).pack()
    run()


def close_app():
    if connection is not None and connection.is_connected():
        connection.close()
    window.destroy()


if __name__ == "__main__":
    window.protocol("WM_DELETE_WINDOW", close_app)
    show_login()
    window.mainloop()
