from person import Person 

class Customer(Person):

  def __init__(self, cid, name, email, phone, city):
        self.__cid = cid
        self.__name = name
        self.__email = email
        self.__phone = phone
        self.__city = city

# Getter Methods

  def get_cid(self):
      return self.__cid

  def get_name(self):
      return self.__name

  def get_email(self):
      return self.__email

  def get_phone(self):
      return self.__phone

  def get_city(self):
      return self.__city

# Setter Methods

  def set_name(self, name):
    self.__name = name

  def set_email(self, email):
      self.__email = email

  def set_phone(self, phone):
       self.__phone = phone

  def set_city(self, city):
        self.__city = city   

# Polymorphism: Method Overriding  
  
  def display(self):
    print("-" * 45)
    print("Customer ID :", self.__cid)
    print("Name        :", self.__name)
    print("Email       :", self.__email)
    print("Phone       :", self.__phone)
    print("City        :", self.__city)
    print("-" * 45)

# Convert object into dictionary

  def to_dict(self):
      return {
        "ID" : self.__cid,
        "Name" : self.__name,
        "Email" : self.__email,
        "Phone" : self.__phone,
        "City" : self.__city
    }
      