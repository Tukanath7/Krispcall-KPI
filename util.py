import pandas as pd


def get_by_role(*roles):
    data = [
    ("Aachal Tiwari", "BE"),
    ("Aanand Rimal", "FE"),
    ("Alish Manandhar", "FE"),
    ("Anant K.C", "BE"),
    ("Anish Var Shrestha", "BE"),
    ("Anisha Jha", "QA"),
    ("Ankit Shrestha", "BE"),
    ("Anuj Bhandari", "BE"),
    ("Apil Raj Acharya", "FE"),
    ("Ashim Chaudhary", "BE"),
    ("Ashish Subedi", "FE"),
    ("Ayushma Kasaju", "QA"),
    ("Bikram Maharjan", "Mobile"),
    ("Chandni Kumari Sah", "QA"),
    ("Deependra Kumar Gupta", "BE"),
    ("Dibash Paudel", "Devops"),
    ("Diwas Regmi", "SM"),
    ("Ghanashyam Khanal", "QA"),
    ("Kapil Bhandari", "BE"),
    ("Karun Mani Dixit", "BA"),
    ("Krisha Joshi", "QA"),
    ("Krishna Neupane", "Devops"),
    ("Krishna Raj Joshi", "BE"),
    ("Kritan Sitaula", "Devops"),
    ("Madhusudan Pandey", "QA"),
    ("Manik Madhikermi", "VP"),
    ("Nirajan Thapa", "FE"),
    ("Nishma Kafle", "BE"),
    ("Pragya Sapkota", "QA"),
    ("Prakriti Manandhar", "QA"),
    ("Pramish Karkee", "BE"),
    ("Ramesh Timalsina", "QA"),
    ("Ritesh Sainju", "FE"),
    ("Riya Vaidhya", "Admin"),
    ("Rohan Baral", "FE"),
    ("Rupesh Shrestha", "TPM"),
    ("Sakar Bhandari", "BE"),
    ("Samip Neupane", "BE"),
    ("Sandeep Kumar Tharu", "Mobile"),
    ("Saroj Rai", "BE"),
    ("Sundeep Parajuli", "QA"),
    ("Sunil Shrestha", "QA"),
    ("Sushan Dristi", "Mobile"),
    ("Tapish Lochan Adhikari", "PO"),
    ("Tashi Lama", "FE"),
    ("Tukanath Paudel", "PM"),
    ("Uttam Dhakal", "QA")]

    data = pd.DataFrame(data, columns=["Name", "Role"])
    # data.index += 1  # Start index from 1
    return data[data['Role'].isin(roles)].reset_index(drop=True)


