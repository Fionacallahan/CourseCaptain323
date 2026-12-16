import csv
import pandas as pd
import matplotlib.pyplot as plt
from src.preprocessing import read_table

def compute_summary_statistics():
    
    #look at the student_cap and see how many classes are capped or over 
    enrolled_data = []
    cap_data = []
    #section = read_table()
    with open("input_data/most_important/student_cap.csv", mode='r') as file:
        reader = csv.reader(file, delimiter='\t')
        next(reader)
        #print(row[2] for row in reader)
        for row in reader: 
            if len(row) < 4:
                continue 

            cap_data.append(int(row[2]))
            enrolled_data.append(int(row[3]))

    j = 0
    capped = 0
    over = 0
    for i in enrolled_data:
        if i  == cap_data[j]:
            capped += 1
        elif i > cap_data[j]:
            over += 1
        j += 1

    print("The number of classes that are capped: ", capped)
    print("The number of sections that are over the limit: ", over)

    #figure out how many sections of a class are offered each term: 
    section = pd.read_csv('input_data/most_important/section.csv')

    sections_per_term = (section.groupby("term_code")["section_id"].count().reset_index(name="total_sections"))

    terms = pd.read_csv('input_data/most_important/terms.csv')

    # Merge the summary with the term information
    sections_per_term = sections_per_term.merge(
    terms[["term_code", "year", "semester"]],
    on="term_code",
    how="left"
    )

    sections_per_term = sections_per_term.sort_values("term_code")

    print(sections_per_term)
    data_visualization(sections_per_term)

def data_visualization(sections_per_term):
    #based on the data from above of looking at several sections in a term, will be helpful to graph this: 
    sections_per_term["term_label"] = (
    sections_per_term["year"].astype(str)
    + " "
    + sections_per_term["semester"]
    )

    plt.figure(figsize=(12, 6))
    plt.bar(
        sections_per_term["term_label"],
        sections_per_term["total_sections"]
    )

    plt.xlabel("Academic Term")
    plt.ylabel("Number of Sections Offered")
    plt.title("Number of Course Sections Offered per Term")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()