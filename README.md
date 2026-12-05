class StudentRecord:
    def __init__(self, student_id, name, section):
        self.student_id = student_id
        self.name = name
        self.section = section


class StudentHashTable:

    def __init__(self, size=11):
        self.size = size
        self.table = [None] * size
        self.DELETED = "<TOMBSTONE>"

    # Hash Function
    def hash_function(self, student_id):
        return student_id % self.size

    # Insert Operation
    def insert(self, student_id, name, section):

        index = self.hash_function(student_id)
        first_deleted = None

        for i in range(self.size):
            pos = (index + i) % self.size

            if self.table[pos] == self.DELETED:
                if first_deleted is None:
                    first_deleted = pos

            elif self.table[pos] is None:
                if first_deleted is not None:
                    pos = first_deleted

                self.table[pos] = StudentRecord(
                    student_id, name, section
                )
                print("Student inserted successfully!")
                return

            elif self.table[pos].student_id == student_id:
                print("Student ID already exists!")
                return

        if first_deleted is not None:
            self.table[first_deleted] = StudentRecord(
                student_id, name, section
            )
            print("Student inserted successfully!")
        else:
            print("Hash table is full!")

    # Search Operation
    def search(self, student_id):

        index = self.hash_function(student_id)

        for i in range(self.size):
            pos = (index + i) % self.size
            record = self.table[pos]

            if record is None:
                break

            if record != self.DELETED:
                if record.student_id == student_id:
                    print("\nStudent Found!")
                    print("ID:", record.student_id)
                    print("Name:", record.name)
                    print("Section:", record.section)
                    return

        print("Student not found!")

    # Delete Operation
    def delete(self, student_id):

        index = self.hash_function(student_id)

        for i in range(self.size):
            pos = (index + i) % self.size
            record = self.table[pos]

            if record is None:
                break

            if record != self.DELETED:
                if record.student_id == student_id:
                    self.table[pos] = self.DELETED
                    print("Student deleted successfully!")
                    return

        print("Student not found!")

    # Display Operation
    def display(self):

        print("\n----- STUDENT HASH TABLE -----")

        for i in range(self.size):
            record = self.table[i]

            if record is None:
                print(i, ":", "EMPTY")

            elif record == self.DELETED:
                print(i, ":", "DELETED")

            else:
                print(
                    i, ":",
                    record.student_id,
                    record.name,
                    record.section
                )


# Main Program
ht = StudentHashTable()

while True:

    print("\n===== STUDENT ID LOOKUP SYSTEM =====")
    print("1. Insert Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Display Students")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Student Name: ")
        section = input("Enter Section: ")

        ht.insert(student_id, name, section)

    elif choice == '2':
        student_id = int(input("Enter Student ID: "))
        ht.search(student_id)

    elif choice == '3':
        student_id = int(input("Enter Student ID: "))
        ht.delete(student_id)

    elif choice == '4':
        ht.display()

    elif choice == '5':
        print("Thank you!")
        break

    else:
        print("Invalid choice! Try again.")
