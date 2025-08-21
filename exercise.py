#Using concept of classes identify atleast seven classes with atleast seven properties/attributes and create atleast seven objects
  

class Student:
    def __init__(self, name, age, year, course, email, major, gpa):
        self.name = name
        self.age = age
        self.grade = year
        self.student_id = course
        self.email = email
        self.major = major
        self.gpa = gpa

# Creating an object from the Student class
Student1 = Student("Henry", 24, 2, "Bass", "hk@gmail.com", "Psychology", 4)        

class Car:
    def __init__(self, make, model, year, color, engine_type, license_plate, mileage):
        self.make = make
        self.model = model
        self.year = year
        self.color = color
        self.engine_type = engine_type
        self.license_plate = license_plate
        self.mileage = mileage

# Creating an object from the Car class
car1 = Car("Toyota", "Corolla", 2022, "Silver", "Hybrid", "UAX123T", 15000)

class Doctor:
    def __init__(self, name, specialization, hospital, license_number, years_experience, email, phone_number):
        self.name = name
        self.specialization = specialization
        self.hospital = hospital
        self.license_number = license_number
        self.years_experience = years_experience
        self.email = email
        self.phone_number = phone_number

# Creating an object from the Doctor class
# we put the phone number on quotes becasue it starts with a "+" 
Doctor1 = Doctor("Dr. Casta","Cardiology", "Njeru Hospital","MD98765", 12, "casta@gmail.com", "+256700123456" )
print(Doctor1.email)

class Book:
    def __init__(self, title, author, isbn, publisher, year_published, genre, pages):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.publisher = publisher
        self.year_published = year_published
        self.genre = genre
        self.pages = pages

# Creating an object from the Book class  
book = Book("The Great Gatsby", "F. Scott Fitzgerald", "9780743273565", "Scribner", 1925, "Fiction", 180)

class House:
    def __init__(self, address, num_bedrooms, num_bathrooms, square_feet, owner, has_garden, price):
        self.address = address
        self.num_bedrooms = num_bedrooms
        self.num_bathrooms = num_bathrooms
        self.square_feet = square_feet
        self.owner = owner
        self.has_garden = has_garden
        self.price = price

# Creating an object from the House class    
house = House("123 Palm Grove, Congo", 4, 3, 2500, "Dodo Grey", True, 450000000)


class University:
    def __init__(self, name, location, ranking, num_students, established_year, chancellor, accreditation_status):
        self.name = name
        self.location = location
        self.ranking = ranking
        self.num_students = num_students
        self.established_year = established_year
        self.chancellor = chancellor
        self.accreditation_status = accreditation_status

# Creating an object from the University class  
university = University("Makerere University", "Kampala, Uganda", 1, 35000, 1922, "Prof. Harriet", "Accredited")
  
class Pet:
    def __init__(self, name, species, breed, age, owner_name, vaccinated, favorite_food):
        self.name = name
        self.species = species
        self.breed = breed
        self.age = age
        self.owner_name = owner_name
        self.vaccinated = vaccinated
        self.favorite_food = favorite_food

# Creating an object from the Pet class    
pet = Pet("Torry", "Dog", "Golden Retriever", 3, "Dorothy", "Yes", "Chicken")

