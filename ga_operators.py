"""
ga_operators.py holds the Genetic Algorithm operators for CourseCaptain.

Our optimization component will keep a population of solutions, evaluate their fitness,
and select certain candidates based on probability. The system will then mutate 
different candidate solutions to introduce variety into the population and finally,
apply elitism to create a new population. 

"""


import random


def initialize_population(population_size=50):
    """
    first step in GA 
    """
    # what is our chromosomes going to look like?? 
    # option: represented as a matrix? 5x5 
    # each slot has a course ID 
    # but different matrices? for the different courses? 



def fitness(chromosome):
    """
    Calculate the fitness of the a certain class schedule
    
    """
    # fitness will be number of non-attacking pairs based on the school that the class is in?
    # thinking integer-valued

def tournament_selection(population, fitnessValues):
    """
    Choose the individuals from population to serve as the parents 
    Choose ones with lowest fitness 
    
    """
    #randomly select subset of chromosomes and choose the one with the highest fitness 

def crossover(parentOne, parentTwo):
    """
    Combine genetic information from selected parents to produce offspring 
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