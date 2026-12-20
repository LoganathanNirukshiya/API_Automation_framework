from utils.data_generator import generate_person_data


def test_generate_person_data():

    person = generate_person_data()

    print(person)

    assert person["fname"] != ""
    assert person["lname"] != ""
    assert "@" in person["email"]