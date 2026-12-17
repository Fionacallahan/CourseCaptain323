"""
ga_operators.py holds the Genetic Algorithm operators for CourseCaptain.

Our optimization component will keep a population of solutions, evaluate their fitness,
and select certain candidates based on probability. The system will then mutate 
different candidate solutions to introduce variety into the population and finally,
apply elitism to create a new population. 

"""


import random
from src.preprocessing import make_time_table, make_section_table, make_room_table, make_room_capacities
from collections import Counter
import copy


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
    courses = make_section_table()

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

def count_conflicts(chromosome, predictions):
    #room_capacities = make_room_capacities()
    enrollment = {}

    #look at conflicts 
    slots = Counter((g["room"], g["time"]) for g in chromosome)
    current_penalties = sum(n - 1 for n in slots.values() if n > 1)

    #return current_penalties
    #look at capacity overflow 
    
    room_capacities = make_room_capacities()
    for i in range(0, len(chromosome)):
        class_room = chromosome[i]["room"]
        for room in room_capacities:
            if class_room == room: 
                if chromosome[i]["course_id"] not in predictions:
                    continue
                if predictions[chromosome[i]["course_id"]] == room_capacities[room]:
                    current_penalties += 1

    return current_penalties



def fitness(chromosome, predictions):
    """
    Calculate the fitness of the a certain class schedule

    Since there is the implementation of the greedy algorithm, 
    this is just the negative number of the costs since we want the chromosome 
    with the highest fitness
    
    """
    return (count_conflicts(chromosome, predictions) * -1)

def tournament_selection(population, predictions):
    """
    USing the tournamnet_selection method, chromosomes will be selected based on their fitness level from the method, 
    `fitness(chromosome)`

    This method was selected based on the results from Homework 5 - it served as the best selection method compared to the 
    Roulette Wheel method. 
    
    """
    contestants = random.sample(population, 3)
    winner = copy.deepcopy(max(contestants, key =lambda ind: fitness(ind, predictions=predictions)))

    return winner


def crossover(parentOne, parentTwo):
    """
    Combine genetic information from selected parents to produce offspring 
    """
    # We will be using uniform crossover because the order does NOT matter very much
    childOne = []
    childTwo = []

    for geneOne, geneTwo in zip(parentOne, parentTwo):
        temp1, temp2 = (geneOne, geneTwo) if random.random() < .5 else (geneTwo, geneOne)
        childOne.append({"course_id": geneOne["course_id"], "room": temp1["room"], "time": temp1["time"]})
        childTwo.append({"course_id": geneOne["course_id"], "room": temp2["room"], "time": temp2["time"]})
        


    return childOne, childTwo

    
def random_assignment_mutation(chromosome, rooms, time, mutation_rate):
    """
    Randomly modify genes to introduce variation with room and time assingments
    """
    # select two positions and reverse the sequence between them
    probability = random.random()
    probability2 = random.random()
    mutated = copy.deepcopy(chromosome)

    for gene in mutated:
        if probability < mutation_rate:
            if probability2 < .5: 
                gene["room"] = random.choice(rooms)
            else:
                gene["time"] = random.choice(time)

    return mutated

def apply_elitism(population, offspring, predictions, elite_size=1):
    """
    Using the default, elite_size = 1, we will preserve the best 
    chromsome from the previous generation and combine them with the best 
    offspring to create next generation

    This method is able to be called recursively when creating generation after generation
    
    """
    new_population = [chromosome.copy() for chromosome in offspring]
    best_indices = []

    # DEBUG
    #index_values = []
    # print(elite_size)
    for j in range(elite_size):
        best_index = None

        for i in range(len(population)):
            if i in best_indices: 
                continue

            if best_index is None or fitness(population[i], predictions) > fitness(population[best_index], predictions):
                best_index = i

        best_indices.append(best_index)

    worst_indices = []
    
    for j in range(elite_size):
        worst_index = None

        for i in range(len(offspring)):
            if i in worst_indices: 
                continue

            if worst_index is None or fitness(offspring[i], predictions) < fitness(offspring[worst_index], predictions):
                worst_index = i

        worst_indices.append(worst_index)
    
    for i in range(elite_size):
        new_population[worst_indices[i]] = population[best_indices[i]].copy()

    return new_population