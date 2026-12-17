import numpy as np
import pandas as pd
import csv

EXCLUDE_STATUS = ["cancelled", "canceled", "inactive"]
SEMESTER_FROM_SUFFIX = {"01" : "Fall", "02" : "Spring"}
NUMERIC = [ "prev_enrolled", "prev_cap", "prev_n_sections","prev_was_full", "same_sem_last_year", "credits"]
CATEGORICAL = ["course_code", "dept_code", "semester"]

def read_table(path, sep=None):
    """Read Excel or delimited text; handles UTF-8 or Windows-1252 encoding."""
    path = str(path)
    if path.lower().endswith((".xlsx", ".xls")):
        df = pd.read_excel(path)
    else:
        if sep is None and path.lower().endswith(".tsv"):
            sep = "\t"
        for enc in ("utf-8", "cp1252"):
            try:
                df = pd.read_csv(path, sep=sep, engine="python", encoding=enc)
                break
            except UnicodeDecodeError:
                continue
    df.columns = df.columns.str.strip()
    return df

def load_course_term(files):
    
    # Read data into dataframes 
    cap = read_table(files["cap"])
    section = read_table(files["section"])
    courses = read_table(files["course"])
    terms = read_table(files["term"])

    # Make course code a string 
    for df in (section, courses):
        df["course_code"] = df["course_code"].astype(str).str.strip()

    # Combines the data by grade level (there is no difference in course enrollment by grade, only by totals)
    cap = cap.groupby("section_id", as_index=False)[["cap", "enrolled"]].sum()

    # Drop sections that were cancelled/inactive
    status = section["status"].astype(str).str.strip().str.lower()
    section = section[~status.isin(EXCLUDE_STATUS)].copy()
    section["closed"] = (status[section.index] == "closed").astype(int)

    # Make merged df using cap from student_cap.csv
    df = (section.drop(columns="cap")
          .merge(cap, on="section_id")
          .merge(courses, on="course_code", how="left"))
    
    ct = (df.groupby(["course_code", "term_code"])
            .agg(enrolled=("enrolled", "sum"),
               cap=("cap", "sum"),
               n_sections=("section_id", "count"),
               section_id=("section_id", list),
               any_closed=("closed", "max"),
               dept_code=("dept_code", "first"),
               credits=("credits", "first"))
            .reset_index())

    # Cleaning 
    
    ct["dept_code"] = ct["dept_code"].astype(str)
    ct["course_code"] = ct["course_code"].astype(str)
    ct = ct.merge(terms, on="term_code", how="left")
    ct["semester"] = ct["semester"].fillna(
        ct["term_code"].astype(str).str[-2:].map(SEMESTER_FROM_SUFFIX))
    return add_lag_features(ct)

def add_lag_features(ct):
    ct = ct.sort_values(["course_code", "term_code"]).copy()
    g = ct.groupby("course_code")

    ct["prev_enrolled"] = g["enrolled"].shift(1)
    ct["prev_cap"] = g["cap"].shift(1)
    ct["prev_n_sections"] = g["n_sections"].shift(1)
    ct["prev_was_full"] = ((ct["prev_enrolled"] >= ct["prev_cap"])
                           | (g["any_closed"].shift(1) == 1)).astype(int)

    # Same semester, previous year (e.g. last Fall for this Fall)
    ct["same_sem_last_year"] = (ct.groupby(["course_code", "semester"])["enrolled"]
                                  .shift(1))
    ct["same_sem_last_year"] = ct["same_sem_last_year"].fillna(ct["prev_enrolled"])

    # First offering of each course has no history -> can't be used for training
    return ct.dropna(subset=["prev_enrolled"]).reset_index(drop=True)

def _read_clean(path):
    #makes sure that all the values read in are clear of errors
    df = pd.read_csv(path, skipinitialspace=True, dtype=str)
    df.columns = df.columns.str.strip()
    return df.apply(lambda col: col.str.strip())

def make_section_table(path="input_data/most_important/section.csv"):
    # just making a list of section IDs
    df = pd.read_csv(path, sep="\t", dtype=str, encoding="cp1252", encoding_errors="replace")
    return df["section_id"]
    
    df.columns = df.columns.str.strip()
    #df = df[df["term_code"] == term].drop_duplicates("section_id")
    # df = df[df["delivery_code"] == "DCAM"]    # uncomment once you've checked the values
    df["cap"] = pd.to_numeric(df["cap"], errors="coerce").fillna(0).astype(int)
    return df[["section_id", "course_code", "cap"]]

    #return course_data

def make_room_capacities(path="input_data/most_important/rooms.csv"):
    df = _read_clean(path)
    return dict(zip(df["Room_ID"], df["Capacity"].astype(int)))

def make_room_table(path="input_data/most_important/rooms.csv"):
    return _read_clean(path)["Room_ID"].tolist()

def make_time_table(path="input_data/most_important/timeslots.csv"):
    return _read_clean(path)["ID"].tolist()   