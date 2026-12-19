import csv
import json
import requests

# Function to calculate grade
def calculate_grade(total):
    if total >= 270:
        return "A"
    elif total >= 240:
        return "B"
    elif total >= 210:
        return "C"
    elif total >= 180:
        return "D"
    else:
        return "F"


# Function to read CSV file
def read_csv(filename):
    students = []

    with open(filename, "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            students.append(row)

    return students


# Function to fetch data from REST API
def fetch_api_data():
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)
    response.raise_for_status()

    data = response.json()

    return data


# Function to calculate total and grade
def process_students(students, api_data):
    result = []

    for student in students:

        total = (
            int(student["python"]) +
            int(student["maths"]) +
            int(student["science"])
        )

        grade = calculate_grade(total)

        student_id = int(student["student_id"])

        extra_info = {}

        for user in api_data:
            if user["id"] == student_id:
                extra_info = {
                    "email": user["email"],
                    "city": user["address"]["city"]
                }
                break

        student_result = {
            "student_id": student_id,
            "name": student["name"],
            "python": int(student["python"]),
            "maths": int(student["maths"]),
            "science": int(student["science"]),
            "total": total,
            "grade": grade,
            "additional_info": extra_info
        }

        result.append(student_result)

    return result


# Function to save data into JSON file
def save_json(data, filename):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)

    print("Data saved successfully!")


# Main function
def main():

    students = read_csv("students.csv")

    api_data = fetch_api_data()

    final_result = process_students(students, api_data)

    save_json(final_result, "students_result.json")

    print("\nStudent Results:")

    for student in final_result:
        print(student["name"], student["total"], student["grade"])


main()