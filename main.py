""" test to write books to CSV file """

import csv

# set the format for the dataset
books = [
    {
        "Title": "Cannery Row",
        "Author": "John Steinbeck",
        "Published": 1955,
    },
    { "Title": "Sweet Thursday",
        "Author": "John Steinbeck",
        "Published": 1956,
    }
]

# set the name of the csv file
data_filename = 'data/books.csv'

# set the name of the columns
data_columns = ["Title", "Author", "Published"]


def main():
    # write the information to the data file
    with open(data_filename, mode = 'w', newline = '') as file:
        writer = csv.DictWriter(file, fieldnames=data_columns)
        writer.writeheader()
        writer.writerows(books)

if __name__ == "__main__":
    main()