#Job class
class Job:
    def __init__(self, company, role, location, status="Applied"):
        self.company = company
        self.role = role
        self.location = location
        self.status = status

    def __str__(self):
        return f"{self.company} | {self.role} | {self.location} | {self.status}"


#Tracker class
import csv

class Tracker:
    def __init__(self, filename="applications.csv"):
        self.filename = filename
        self.applications = []
        self.load_applications()
    def load_applications(self):
        try:
            with open(self.filename, "r", newline="") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row:  # skip empty rows
                        self.applications.append(Job(*row))
        except FileNotFoundError:
            open(self.filename, "w").close()
    def save_applications(self):
        with open(self.filename, "w", newline="") as file:
            writer = csv.writer(file)
            for job in self.applications:
                writer.writerow([job.company, job.role, job.location, job.status])

    #Add a new application
    def add_application(self):
        company = input("Enter company name: ")
        role = input("Enter role: ")
        location = input("Enter location: ")
        job = Job(company, role, location)
        self.applications.append(job)
        self.save_applications()
        print("Application added successfully!")

    #View all applications
    def view_applications(self):
        if not self.applications:
            print("No applications found.")
        else:
            print("\nAll Applications:")
            for i, job in enumerate(self.applications, start=1):
                print(f"{i}. {job}")

    #Update application status
    def update_status(self):
        self.view_applications()
        index = int(input("Enter the number of application to update: ")) - 1
        if 0 <= index < len(self.applications):
            new_status = input("Enter new status (Applied/Interviewed/Rejected/Offered): ")
            self.applications[index].status = new_status
            self.save_applications()
            print("Status updated successfully!")
        else:
            print("Invalid selection.")

    #Delete an application
    def delete_application(self):
        self.view_applications()
        index = int(input("Enter the number of application to delete: ")) - 1
        if 0 <= index < len(self.applications):
            removed = self.applications.pop(index)
            self.save_applications()
            print(f"Deleted application: {removed}")
        else:
            print("Invalid selection.")

def main():
    tracker = Tracker()
    while True:
        print("\nJob Application Tracker Menu:")
        print("1. Add Application")
        print("2. View Applications")
        print("3. Update Status")
        print("4. Delete Application")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            tracker.add_application()
        elif choice == "2":
            tracker.view_applications()
        elif choice == "3":
            tracker.update_status()
        elif choice == "4":
            tracker.delete_application()
        elif choice == "5":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()

