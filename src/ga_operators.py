"""
ga_operators.py holds the Genetic Algorithm operators for CourseCaptain.

Our optimization component will keep a population of solutions, evaluate their fitness,
and select certain candidates based on probability. The system will then mutate 
different candidate solutions to introduce variety into the population and finally,
apply elitism to create a new population. 

"""


import random
from src.preprocessing import make_course_table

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

    # TODO: create these lists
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

    #TODO: is this actually tournament selection?
    contestants = random.sample(population, min(tournament_size, len(population)))

    for i in population: 
        fitness_weights.append(fitness(i))

    #randomly select subset of chromosomes and choose the one with the highest fitness 
    selected = random.choices(population, weights = fitness_weights, k = 1)[0]
    return selected.copy() 

def crossover(parentOne, parentTwo):
    """
    TODO: Combine genetic information from selected parents to produce offspring 
    """
    # We will be using uniform crossover because the order does NOT matter very much
    child = []

    for geneOne, geneTwo in zip(parentOne, parentTwo):

        #TODO: what happens if this is not true??
        if geneOne["course_id"] == geneTwo["course_id"]:
            selected_gene = random.choice([geneOne, geneTwo])
            assignment = {"course_id": geneOne["course_id"],
            "room": selected_gene["room"],
            "time": selected_gene["time"]}

            child.append(assignment)

        else:
            pass

    return child

    
def random_assignment_mutation(chromosome, rooms, time, mutation_rate):
    """
    Randomly modify genes to introduce variation with room and time assingments
    """
    # select two positions and reverse the sequence between them
    probability = random.random()
    chromosome_copy = [gene.copy() for gene in chromosome]
    
    for gene in chromosome_copy:

        if probability < mutation_rate:
            if random.choice(["room", "time"]) == "room":
                gene["room"] = random.choice(rooms)

            else: 
                gene["time"] = random.choice(time)

    return chromosome_copy


def apply_elitism(population, offspring, elite_size=1):
    """
    Using the default, elite_size = 1, we will preserve the best 
    chromsome from the previous generation and combine them with the best 
    offspring to create next generation

    This method is able to be called recursively when creating generation after generation
    
    """
    new_population = [chromosome.copy() for chromosome in offspring]
    best_indices = []

    #index_values = []
    for j in range(elite_size):
        best_index = None

        for i in range(len(population)):
            if i in best_indices: 
                continue

            if best_index is None or fitness(population[i]) > fitness(population[best_index]):
                best_index = i

        best_indices.append(best_index)

    worst_indices = []
    
    for j in range(elite_size):
        worst_index = None

        for i in range(len(offspring)):
            if i in worst_indices: 
                continue

            if worst_index is None or fitness(offspring[i]) < fitness(offspring[worst_index]):
                worst_index = i

        worst_indices.append(worst_index)
    
    for i in range(elite_size):
        new_population[worst_indices[i]] = population[best_indices[i]].copy()

    return new_population