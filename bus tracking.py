import json
Users = {
    'omkar jagdale':{'password':'omkar123','role':'Faculty','pending fare' : 0,'balance':2300},
    'pratik yadav':{'password':'pratik123','role':'Student','pending fare' : 0,'balance':1500},
    'aditya jagtap':{'password':'aditya123','role':'Student','pending fare' : 0,'balance':1200},
    'payal jagdale':{'password':'payal123','role':'Student','pending fare' : 0,'balance':2000},
    'kishor shirke':{'password':'kishor123','role':'Student','pending fare' : 0,'balance':1800},
        }

stations = ['nerul','cbd belapur','kharghar','kamothe','kalamboli','khanda colony', 'panvel','shedung','rasayani']

def login():
    user_id = input("Enter User ID: ")

    if user_id in Users:
        password = input("Enter Password: ")
        if password == Users[user_id]['password']:
            print("Login Successful!!")
            return user_id
        else:
            print("Incorrect password.")
    else:
        print("User ID not found.")

    return None

def save_users():
    with open('users.json', 'w') as f:
        json.dump(Users, f)

def load_users():
    global Users
    try:
        with open('users.json', 'r') as f:
            Users = json.load(f)
    except FileNotFoundError:
        Users = {}



def register():
  user_id = input("enter User_Id : ")
  password = input("enter Password : ")
  role = input("Are you a Studet or Faculty? ")
  Users[user_id] = {'password': password, 'role': role, 'pending fare' : 0, 'balance': 0}
  print("Registration Successful!")

def get_distance(start_station, end_station):
  try:
    start_index = stations.index(start_station.lower())
    end_index = stations.index(end_station.lower())
    distance = abs(start_index - end_index)
    return distance
  except ValueError:
    print("Invalid station name entered.")
    return None


def calculate_fare(distance, role):
  if role == 'Faculty':
    fare = distance * 15
  elif role == 'Student':
    fare = distance * 10
  else:
    fare = distance * 20
  return fare

def book_ticket(user_id, start_station, end_station):
  distance = get_distance(start_station, end_station)
  if distance is not None:
    fare = calculate_fare(distance, Users[user_id]['role'])

    if Users[user_id]['balance'] >= fare:
      Users[user_id]['balance'] -= fare
      Users[user_id]['pending fare'] += fare
      print("Ticket booked successfully!")
      print(f"Remaining balance: {Users[user_id]['balance']}")
    else:
      pending_fare = fare - Users[user_id]['balance']
      Users[user_id]['pending fare'] += pending_fare
      Users[user_id]['balance'] = 0
      print("Insufficient balance.")
      print(f"Pending fare: {Users[user_id]['pending fare']}")

def view_pending_fare(user_id):
  pending_fare = Users[user_id]['pending fare']
  if pending_fare == 0:
    print("No pending fare.")
  elif pending_fare > 0:
    print("Pending fare:", pending_fare)

def view_balance(user_id):
  balance = Users[user_id]['balance']
  print("Balance:", balance)

def recharge(user_id, amount):
  Users[user_id]['balance'] += amount
  print("Recharge successful!")
  print(f"New balance: {Users[user_id]['balance']}")


def clear_pending_fare(user_id):
    Users[user_id]['pending fare'] = 0
    print("Pending fare cleared.")

def main():
  load_users()
  while True:
    print("1. Login")
    print("2. Register")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == '1':
      user_id = login()
      if user_id:
        while True:
          print("\n User House")
          print("1. Book Ticket")
          print("2. View Pending Fare")
          print("3. View Balance")
          print("4. Recharge")
          print("5. Clear Pending Fare")
          print("6. Logout")
          user_choice = input("Enter your choice: ")

          if user_choice == '1':
            start_station = input("Enter start station: ")
            end_station = input("Enter end station: ")
            book_ticket(user_id, start_station, end_station)
          elif user_choice == '2':
            view_pending_fare(user_id)
          elif user_choice == '3':
            view_balance(user_id)
          elif user_choice == '4':
            try:
              amount = float(input("Enter recharge amount: "))
              recharge(user_id, amount)
            except ValueError:
              print("Invalid amount. Please enter a number.")
          elif user_choice == '5':
            clear_pending_fare(user_id)
          elif user_choice == '6':
            print("Logged out successfully!")
            break
          else:
            print("Invalid choice. Please try again.")
      else:
        print("Login failed. Please try again.")

    elif choice == '2':
      register()
    elif choice == '3':
      print("Exiting the program.")
      break
    else:
      print("Invalid choice. Please try again")