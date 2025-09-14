# name: (Kogee Dozier)
# Class: (CIS261)
# Lab: Employee Payroll System
# Date: (9/13/2025)

def get_input(prompt, min_val=0, max_val=float('inf')):
    """Get and validate numeric input from user."""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            else:
                print(f"Value must be between {min_val} and {max_val}.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculate_pay(hours, rate, tax_rate):
    """Calculate gross pay, tax amount, and net pay."""
    gross_pay = hours * rate
    tax = gross_pay * tax_rate
    net_pay = gross_pay - tax
    return gross_pay, tax, net_pay

def display_employee(name, hours, rate, gross, tax, net):
    """Display information for a single employee."""
    print(f"\nEmployee: {name}")
    print(f"Hours Worked: {hours:.2f}")
    print(f"Hourly Rate: ${rate:.2f}")
    print(f"Gross Pay: ${gross:.2f}")
    print(f"Tax: ${tax:.2f}")
    print(f"Net Pay: ${net:.2f}")

def display_totals(total_employees, total_hours, total_gross, total_tax, total_net):
    """Display summary totals."""
    print("\n--- Payroll Summary ---")
    print(f"Employees Processed: {total_employees}")
    print(f"Total Hours: {total_hours:.2f}")
    print(f"Total Gross Pay: ${total_gross:.2f}")
    print(f"Total Tax: ${total_tax:.2f}")
    print(f"Total Net Pay: ${total_net:.2f}")

def main():
    total_employees = 0
    total_hours = 0
    total_gross = 0
    total_tax = 0
    total_net = 0

    while True:
        name = input("Enter employee name (or 'END' to quit): ")
        if name.upper() == "END":
            break

        hours = get_input("Enter hours worked: ", 0)
        rate = get_input("Enter hourly rate: $", 0)
        tax_rate = get_input("Enter tax rate (as a decimal, e.g., 0.15 for 15%): ", 0, 1)

        gross, tax, net = calculate_pay(hours, rate, tax_rate)
        display_employee(name, hours, rate, gross, tax, net)

        total_employees += 1
        total_hours += hours
        total_gross += gross
        total_tax += tax
        total_net += net

    if total_employees > 0:
        display_totals(total_employees, total_hours, total_gross, total_tax, total_net)
    else:
        print("No employees were processed.")

if __name__ == "__main__":
    main()