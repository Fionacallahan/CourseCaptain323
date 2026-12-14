"""
Implementation of our program including Linear Regression and Genetic Algorithms

"""
from src.ga_operators import (initialize_population, fitness, crossover, inversion_mutation, tournament_selection, apply_elitism)
import random

def genetic_algorithm():
    """
    need to: 
        1. initialize population
        2. selection: tournament selection
        3. order_crossover? optional
        4. mutate: inversion 
        5. create new population, apply elitism 

    NEED to repeat until a stopping criterion is met: satisfactory fitness: NO CONFLICTS
    
    """
    population = initialize_population
    chromosome = population[1]
    target = fitness(chromosome)

    while target > 2: #OR ANY OTHER STOPPING CONDITION 
        fitness_values = [fitness(individual) for individual in population]
        new_population = []

        while len(new_population) < len(population):

            #selection - torunament_selection
            parentOne = tournament_selection(population, fitness_values)
            parentTwo = tournament_selection(population, fitness_values)

            #Crossover
            childOne, childTwo = crossover(parentOne, parentTwo)

            #mutation: inversion
            mutation_rate = .5
            childOne = inversion_mutation(childOne, mutation_rate)
            childTwo = inversion_mutation(childTwo, mutation_rate)


            new_population.append(childOne)
            new_population.append(childTwo)

            elite_size = ""
            final_population = apply_elitism(population, new_population, elite_size) 
            population = final_population


def linear_regression():
    """
    need to: 
        predict the enrollment number for each course for an upcoming semester

    """
    