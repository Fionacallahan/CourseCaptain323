# Course Captain Final Project

## What is our project? 

Our system, Course Captain, aims to aid the growing course scheduling problem that several universities face. With the combination of Linear Regression to predict enrollment numbers for an upcoming Semester and Genetic Algorithms to optimize the course offerings, suggestions are provided to set up the schedule with the least amount of conflicts in terms of course capacities, time slots, and instructors. 

## How to Run our Project?

The main project is ran through the notebook, 'finalProject.ipynb'
* on command line: jupyter execute finalProject.ipyb
* through vsCode: run all cells of jupyter notebook and look at output - we have already added several markdown cells full of model evaluation, data processing, and comparison to a baseline algorithm


## How our Project is Organized?

`finalProject.ipynb`: The main notebook to see data processing methods, the exploratory data analysis, model training and hyperparameter tuning, algorithm implementation and model evaluation. 

`src`: a folder that contains regression.py, prepreocessing.py, implementation.py, and ga_operators.py. Because our project is built out of a jupyter notebook,these files serve as the "behind the scenes" of our program. The methods of each model, linear regression and genetic algorithms, are held in their own class, and then held in the implementation file to be called upon by our Jupyter notebook. 

`input_data`: the folder that contains the datasets we will be working with. In the most_important folder, the csv files that we call upon are held here for easy access. In the less_important folder are files that we most likely are not using in the program, but still important to store for future opportunities with Course Captain. 

