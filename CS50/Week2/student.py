class Student:
    def __init__(self, name, house): #instance method: for initializing content of the object for a class
        if not name :
            raise ValueError("Missing name") #to raise our own exception to signal error
        if house not in ["Gry", "HUff", "Raven", "Sly"]:
            raise ValueError("Invalid House")

        self.name = name
        self.house = house


def main():
    student = get_student()
    print(f"{student.name} from {student.house}")


def get_student():
    name = input("Name: ")
    house = input("House: ")
    
    return Student(name, house)  # Creating objects of the class. CONSTRUCTOR CALL
    

    

    if __name__=="__main__":
        main()