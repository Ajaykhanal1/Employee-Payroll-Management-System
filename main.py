import copy

# ==============================
# 1. INITIAL DATA (Nested Dictionary)
# ==============================

employees = {
    1: {"name": "Ram", "department": "IT", "salary": 50000},
    2: {"name": "Sita", "department": "HR", "salary": 45000}
}

print("\nInitial Employee Records:")
print(employees)

# ==============================
# 2. DICTIONARY METHODS
# ==============================

# Add new employee
employees[3] = {"name": "Hari", "department": "Finance", "salary": 40000}

# Update salary
employees[1]["salary"] += 5000

# Safe access
print("\nSearching Employee ID 5:")
print(employees.get(5, "Employee not found"))

# Remove employee
employees.pop(2)

print("\nAfter add, update, remove:")
print(employees)

# ==============================
# 3. DICTIONARY COMPREHENSION
# ==============================

# Salary report
salary_report = {
    emp_id: info["salary"]
    for emp_id, info in employees.items()
}

print("\nSalary Report (Dictionary Comprehension):")
print(salary_report)

# ==============================
# 4. CHOOSING RIGHT DATA STRUCTURE
# ==============================
# Dictionary chosen for fast ID-based lookup

# ==============================
# 5. DATA STRUCTURE COMPARISON
# ==============================

print("\nData Structure Comparison:")
print("Employee ID 1 in dictionary:", 1 in employees)

emp_id_list = [1, 2, 3]
print("Employee ID 1 in list:", 1 in emp_id_list)

# ==============================
# 6. MEMORY BEHAVIOR
# ==============================

backup_employees = employees
backup_employees[1]["salary"] = 0

print("\nMemory Behavior:")
print("Original salary after backup change:", employees[1]["salary"])

# ==============================
# 7. MUTABLE VS IMMUTABLE
# ==============================

# Immutable
emp_id = 1
emp_id = 10  # new object

# Mutable
employees[1]["department"] = "Engineering"

print("\nMutable vs Immutable:")
print("Updated department:", employees[1]["department"])

# ==============================
# 8. COPYING OBJECTS
# ==============================

employees_copy = employees.copy()

# ==============================
# 9. SHALLOW COPY
# ==============================

shallow_backup = copy.copy(employees)
shallow_backup[1]["salary"] = 99999

print("\nShallow Copy Effect:")
print("Original salary after shallow copy:", employees[1]["salary"])

# ==============================
# 10. DEEP COPY
# ==============================

deep_backup = copy.deepcopy(employees)
deep_backup[1]["salary"] = 30000

print("\nDeep Copy Effect:")
print("Original salary after deep copy:", employees[1]["salary"])

# ==============================
# FINAL DISPLAY
# ==============================

print("\nFinal Records:")
print("Original Employees:", employees)
print("Shallow Backup:", shallow_backup)
print("Deep Backup:", deep_backup)
