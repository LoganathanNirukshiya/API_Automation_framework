from faker import Faker

fake = Faker()


def generate_person_data():

    person = {
        "fname": fake.first_name(),
        "lname": fake.last_name()
    }

    return person