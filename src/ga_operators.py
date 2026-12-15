"""
ga_operators.py holds the Genetic Algorithm operators for CourseCaptain.

Our optimization component will keep a population of solutions, evaluate their fitness,
and select certain candidates based on probability. The system will then mutate 
different candidate solutions to introduce variety into the population and finally,
apply elitism to create a new population. 

"""


import random
from preprocessing import make_course_table

def initialize_population(population_size=50):
    """
    The first step in a Genetic Algorithm 

    Due to the nature of how chromosomes are represented, the first step 
    is randomly creating a chromosome, and then creating a population of these chromosomes. 

    The initial population size is 50, but depending on how model evaluation goes, 
    the user is able to switch it to gain a better result. 
    """
    # a chromosome is represented as: 
    # a dictionary: "course ID": ____, "room": ___, "time": ___
    # this is done in the create_chromosome class
    courses = make_course_table()
    rooms = make_room_table()
    times = make_time_table()

    population = []
    
    
    for i in range(population_size): 
        chromosome = create_chromosome(courses, rooms, times)
        population.append(chromosome)

    return population

def create_chromosome(courses, rooms, times):
    individual = []

    for course in courses: 
        assignment = {"course_id": course, 
                      "room": random.choice(rooms),
                      "time": random.choice(times)}

        individual.append(assignment)

    return individual


def fitness(chromosome):
    """
    TODO: Calculate the fitness of the a certain class schedule
    
    """


    # fitness will be number of non-attacking pairs based on the school that the class is in?
    # thinking integer-valued

def tournament_selection(population):
    """
    USing the tournamnet_selection method, chromosomes will be selected based on their fitness level from the method, 
    `fitness(chromosome)`

    This method was selected based on the results from Homework 5 - it served as the best selection method compared to the 
    Roulette Wheel method. 
    
    """
    fitness_weights = []

    for i in population: 
        fitness_weights.append(fitness(i))

    #randomly select subset of chromosomes and choose the one with the highest fitness 
    selected = random.choices(population, weights = fitness_weights, k = 1)[0]
    return selected.copy() 

def crossover(parentOne, parentTwo):
    """
    TODO: Combine genetic information from selected parents to produce offspring 
    """
    # WAYS: order cross-over or multi-point would be most beneficial! 
    
    
    pass

def inversion_mutation(chromosome, mutation_rate):
    """
    Randomly modify genes to introduce variation
    """
    # select two positions and reverse the sequence between them
    probability = random.random()
    chromosome_copy = chromosome.copy()
    if probability < mutation_rate:
        first_index, second_index = sorted(
            random.sample(range(len(chromosome)), 2)
        )

        chromosome_copy[first_index:second_index + 1] = reversed(
            chromosome_copy[first_index:second_index + 1]
        )


    return chromosome_copy


def apply_elitism(population, offspring, elite_size=1):
    pass