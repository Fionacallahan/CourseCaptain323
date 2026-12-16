import csv
import pandas as pd
import matplotlib.pyplot as plt
from src.preprocessing import read_table

# def compute_summary_statistics():
    
#     #look at the student_cap and see how many classes are capped or over 
#     enrolled_data = []
#     cap_data = []
#     #section = read_table()
#     with open("input_data/most_important/student_cap.csv", mode='r') as file:
#         reader = csv.reader(file)
#         next(reader)

#         for row in reader:
#             if len(row) >= 4:
#                 enrolled_data.append(int(row[3]))
#                 cap_data.append(int(row[2]))

#         #enrolled_data = [int(row[3]) for row in reader]
#         #cap_data = [int(row[2]) for row in reader]

#     #j = 0
#     capped = 0
#     over = 0

#     for i in range(len(enrolled_data)):
#         if enrolled_data[i] == cap_data[i]:
#             capped += 1

#         elif enrolled_data[i] > cap_data[i]:
#             over += 1
#     # for i in enrolled_data:
#     #     if i  == cap_data[j]:
#     #         capped += 1
#     #     elif i > cap_data[j]:
#     #         over += 1
#     #     j += 1

#     print("The number of classes that are capped: ", capped)
#     print("The number of sections that are over the limit: ", over)

#     #figure out how many sections of a class are offered each term: 
#     section = pd.read_csv("input_data/most_important/section.csv", sep="\t", encoding="cp1252")

#     sections_per_term = (section.groupby("term_code")["section_id"].count().reset_index(name="total_sections"))

#     terms = pd.read_csv("input_data/most_important/term.csv", sep="\t", encoding="cp1252")

#     # Merge the summary with the term information
#     sections_per_term = sections_per_term.merge(
#     terms[["term_code", "year", "semester"]],
#     on="term_code",
#     how="left"
#     )

#     sections_per_term = sections_per_term.sort_values("term_code")

#     print(sections_per_term)
#     data_visualization(sections_per_term)

def capacity_summary_statistics():

    enrolled_data = []
    cap_data = []
<<<<<<< HEAD
=======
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
>>>>>>> eddd53884b7b15bf0d0ace0d6c416ef27ef1630a

    with open("input_data/most_important/student_cap.csv", mode='r', encoding="cp1252") as file:
        reader = csv.reader(file, delimiter="\t")
        next(reader)

        for row in reader:
            if len(row) >= 4:
                enrolled_data.append(int(row[3]))
                cap_data.append(int(row[2]))

    capped = 0
    over = 0

    for i in range(len(enrolled_data)):
        if enrolled_data[i] == cap_data[i]:
            capped += 1

        elif enrolled_data[i] > cap_data[i]:
            over += 1

    print("Number of classes at capacity:", capped)
    print("Number of classes over capacity:", over)

<<<<<<< HEAD

def sections_per_term_stats():

    section = pd.read_csv("input_data/most_important/section.csv", sep="\t", encoding="cp1252")

    sections_per_term = (section.groupby("term_code")["section_id"].count().reset_index(name="total_sections"))

    terms = pd.read_csv("input_data/most_important/term.csv", sep="\t", encoding="cp1252")
=======
    #figure out how many sections of a class are offered each term: 
    section = pd.read_csv('input_data/most_important/section.csv')

    sections_per_term = (section.groupby("term_code")["section_id"].count().reset_index(name="total_sections"))

    terms = pd.read_csv('input_data/most_important/terms.csv')
>>>>>>> eddd53884b7b15bf0d0ace0d6c416ef27ef1630a

    sections_per_term = sections_per_term.merge(terms[["term_code", "year", "semester"]], on="term_code", how="left")

    sections_per_term = sections_per_term.sort_values("term_code")

    print(sections_per_term)

    return sections_per_term


def enrollment_summary_statistics(course_terms):

    print("Enrollment Summary Statistics:")
    print("Average Enrollment:", course_terms["enrolled"].mean())
    print("Median Enrollment:", course_terms["enrolled"].median())
    print("Minimum Enrollment:", course_terms["enrolled"].min())
    print("Maximum Enrollment:", course_terms["enrolled"].max())
    print("Standard Deviation:", course_terms["enrolled"].std())

    print("Average Previous Enrollment:", course_terms["prev_enrolled"].mean())

def enrollment_visualization(course_terms):

    plt.figure(figsize=(8, 6))

    plt.scatter(
        course_terms["prev_enrolled"],
        course_terms["enrolled"],
        alpha=0.5
    )

    plt.xlabel("Previous Enrollment")
    plt.ylabel("Current Enrollment")
    plt.title("Previous Enrollment vs. Current Enrollment")

    plt.tight_layout()
    plt.show()

def semester_enrollment_visualization(course_terms):

    avg_enrollment = course_terms.groupby("semester")["enrolled"].mean()

    plt.figure(figsize=(8, 6))

    avg_enrollment.plot(kind="bar")

    plt.xlabel("Semester")
    plt.ylabel("Average Enrollment")
    plt.title("Average Course Enrollment by Semester")

    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()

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