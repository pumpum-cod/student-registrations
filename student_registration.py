# Student Registration System

class StudentRegistration:
    def __init__(self):
        self.students = []
    
    def add_student(self, student_id, name, email, phone, major):
        """Add a new student to the system"""
        student = {
            'id': student_id,
            'name': name,
            'email': email,
            'phone': phone,
            'major': major
        }
        self.students.append(student)
        print(f"Student {name} added successfully!")
        return student
    
    def remove_student(self, student_id):
        """Remove a student from the system"""
        for student in self.students:
            if student['id'] == student_id:
                self.students.remove(student)
                print(f"Student {student['name']} removed successfully!")
                return True
        print(f"Student with ID {student_id} not found!")
        return False
    
    def list_four_students(self):
        """List the first 4 students"""
        if not self.students:
            print("No students registered yet!")
            return []
        
        students_to_list = self.students[:4]
        print("\n=== First 4 Students ===")
        for student in students_to_list:
            print(f"ID: {student['id']}, Name: {student['name']}, Email: {student['email']}, Phone: {student['phone']}, Major: {student['major']}")
        return students_to_list
    
    def list_all_students(self):
        """List all students information"""
        if not self.students:
            print("No students registered yet!")
            return []
        
        print("\n=== All Students Information ===")
        for student in self.students:
            print(f"\nID: {student['id']}")
            print(f"Name: {student['name']}")
            print(f"Email: {student['email']}")
            print(f"Phone: {student['phone']}")
            print(f"Major: {student['major']}")
        return self.students
    
    def update_student(self, student_id, **kwargs):
        """Update student information"""
        for student in self.students:
            if student['id'] == student_id:
                for key, value in kwargs.items():
                    if key in student:
                        student[key] = value
                print(f"Student {student['name']} updated successfully!")
                return student
        print(f"Student with ID {student_id} not found!")
        return None


# Main Program
if __name__ == "__main__":
    registration = StudentRegistration()
    
    # Add some sample students
    registration.add_student(1, "John Doe", "john@example.com", "123-456-7890", "Computer Science")
    registration.add_student(2, "Jane Smith", "jane@example.com", "234-567-8901", "Engineering")
    registration.add_student(3, "Mike Johnson", "mike@example.com", "345-678-9012", "Mathematics")
    registration.add_student(4, "Emily Davis", "emily@example.com", "456-789-0123", "Physics")
    registration.add_student(5, "David Wilson", "david@example.com", "567-890-1234", "Chemistry")
    
    # Display menu and options
    while True:
        print("\n=== Student Registration System ===")
        print("1. Add Student")
        print("2. Remove Student")
        print("3. List 4 Students")
        print("4. List All Students")
        print("5. Update Student")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == "1":
            sid = int(input("Enter Student ID: "))
            name = input("Enter Name: ")
            email = input("Enter Email: ")
            phone = input("Enter Phone: ")
            major = input("Enter Major: ")
            registration.add_student(sid, name, email, phone, major)
        
        elif choice == "2":
            sid = int(input("Enter Student ID to remove: "))
            registration.remove_student(sid)
        
        elif choice == "3":
            registration.list_four_students()
        
        elif choice == "4":
            registration.list_all_students()
        
        elif choice == "5":
            sid = int(input("Enter Student ID to update: "))
            print("Enter the fields you want to update (leave blank to skip):")
            name = input("New Name: ") or None
            email = input("New Email: ") or None
            phone = input("New Phone: ") or None
            major = input("New Major: ") or None
            
            updates = {}
            if name:
                updates['name'] = name
            if email:
                updates['email'] = email
            if phone:
                updates['phone'] = phone
            if major:
                updates['major'] = major
            
            registration.update_student(sid, **updates)
        
        elif choice == "6":
            print("Exiting... Goodbye!")
            break
        
        else:
            print("Invalid choice! Please try again.")
