contacts={}
def add_contact(name, phone):
    contacts[name]=phone
def search_contact(name):
    return contacts.get(name, "Not Found")
if __name__=="__main__":
    add_contact("Arun", "9876543210")
    add_contact("Priya", "1234567890")
    print("Arun's number: ", search_contact("Arun"))
    print("Search Kabir: ", search_contact("Kabir"))