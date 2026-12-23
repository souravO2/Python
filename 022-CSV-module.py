import csv

# if the delimiter is not ',' we have to explicitly mention it on reader

with open("./CSV/csv-for-22.csv", "r") as csv_file:
    csv_reader = csv.reader(csv_file, delimiter=",")
    print(csv_reader)  # <_csv.reader object at 0x74f664749310>
    # next(csv_reader) # ignores the first value of csv

    for line in csv_reader:
        print(line)  # ['Jack', 'Nelson', 'jack.nelson29@example.com']

    with open("./CSV/new_names.csv", "w") as new_file:
        csv_writer = csv.writer(new_file, delimiter="-")
        for line in csv_reader:
            csv_writer.writerow(line)


# using DictReader
with open("./CSV/csv-for-22.csv", "r") as csv_dict_file:
    csv_reader2 = csv.DictReader(csv_dict_file)
    with open("./CSV/new-dict-names.csv", "w") as dict_new_file:
        fieldnames = ["first_name", "last_name"]
        csv_writer2 = csv.DictWriter(
            dict_new_file, fieldnames=fieldnames, delimiter="\t"
        )

        csv_writer2.writeheader()

        for line in csv_reader2:
            del line["email"]
            csv_writer2.writerow(line)

    csv_dict_file.seek(0)  # to reuse the same opened file

    for line in csv_reader2:
        print(line["email"])  # just if wanna access the email
        print(
            line
        )  # {'first_name': 'Emma', 'last_name': 'Johnson', 'email': 'emma.johnson02@example.com'}
