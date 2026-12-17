"""
Implementation of our program including Linear Regression and Genetic Algorithms

"""
from src.ga_operators import initialize_population, fitness, crossover, random_assignment_mutation, tournament_selection, apply_elitism, count_conflicts
import random
from src.preprocessing import make_room_table, make_section_table, make_time_table, make_room_capacities
#from src.GreedyStrategy import (calculate_cost, is_valid_assignment)
import heapq
from collections import Counter
import pandas as pd


def genetic_algorithm(predictions, max_generations=10):
    """
    need to: 
        1. initialize population
        2. selection: tournament selection
        3. order_crossover? optional
        4. mutate: inversion 
        5. create new population, apply elitism 

    NEED to repeat until a stopping criterion is met: satisfactory fitness: NO CONFLICTS
    
    """
    population = initialize_population(population_size=50)
    
    #debugging: 
    #print("initial population size:", len(population))
    chromosome = population[1]
    #target = fitness(chromosome)
    courses, rooms, times = make_section_table(), make_room_table(), make_time_table()
    best = max(population, key=lambda ind: fitness(ind, predictions=predictions))


    for gen in range(max_generations):
        #fitness_values = [fitness(individual) for individual in population]
        new_population = []
        #print("gen", gen, "population size:", len(population))

        while len(new_population) < len(population):

            #selection - torunament_selection
            parentOne = tournament_selection(population, predictions)
            parentTwo = tournament_selection(population, predictions)

            #Crossover
            childOne, childTwo = crossover(parentOne, parentTwo)

            #mutation: inversion
            mutation_rate = .5

            
            childOne = random_assignment_mutation(childOne, rooms, times, mutation_rate)
            childTwo = random_assignment_mutation(childTwo, rooms, times, mutation_rate)


            new_population.append(childOne)
            new_population.append(childTwo)

            #elite_size = 
        final_population = apply_elitism(population, new_population, predictions, elite_size=1) 
        population = final_population
        best = max(population, key=lambda ind: fitness(ind, predictions=predictions))
            
        #our second stopping condition technically
        if count_conflicts(best, predictions) == 0:
            break


    return best, count_conflicts(best, predictions)

#time for greedy algorithm: 
CONFLICT_PENALTY = 1000

def is_valid_assignment(course, room, time, schedule):
    return not any(a["room"] == room and a["time"] == time for a in schedule)


def calculate_cost(course, room, time, schedule):
    cost = 0
    if not is_valid_assignment(course, room, time, schedule):
        cost += CONFLICT_PENALTY
    # Soft preference: spread courses across time slots
    cost += sum(1 for a in schedule if a["time"] == time)
    # Extend: + penalty if room capacity < course enrollment, instructor clash, etc.
    return cost

def greedy_scheduling(predictions):
    courses, rooms, times = make_section_table(), make_room_capacities(), make_time_table()

    heap = [(-predictions.get(c, 0), i, c) for i, c in enumerate(courses)]
    heapq.heapify(heap)

    schedule = []
    occupied = set()          # (room, time) pairs already used
    load = Counter()          # courses per time slot

    while heap:
        _, _, course = heapq.heappop(heap)
        best_cost, best_slot = None, None
        for room in rooms:
            for time in times:
                size = predictions.get(course, 0)
                cap = rooms[room]
                cost = load[time]

                if (room, time) in occupied:
                    cost += CONFLICT_PENALTY

                if size > cap:
                    cost += CONFLICT_PENALTY
                else:
                    cost += (cap - size) * 0.01

                if best_cost is None or cost < best_cost:
                    best_cost, best_slot = cost, (room, time)
        room, time = best_slot
        schedule.append({"course_id": course, "room": room, "time": time})
        occupied.add(best_slot)
        load[time] += 1

    return schedule, count_conflicts(schedule, predictions)


def random_scheduling(predictions):
    """Baseline: assign each course to a uniformly random (room, time)."""
    random_var = random.Random()   # own RNG so runs are reproducible and don't touch global state
    courses, rooms, times = make_section_table(), make_room_table(), make_time_table()

    schedule = [
        {"course_id": c, "room": random_var.choice(rooms), "time": random_var.choice(times)}
        for c in courses
    ]
    return schedule, count_conflicts(schedule, predictions)

def schedule_grid(schedule):
    df = pd.DataFrame(schedule)
    return df.pivot_table(
        index="room", columns="time", values="course_id",
        aggfunc=lambda s: " / ".join(map(str, s)), fill_value=""
    )


"""
def greedy_scheduling():

    A greedy scheduling approach will be used as our baseline model in comparison 
    with the genetic_algorithm model. It will provide a finalized course scheduling, as well, 
    and be evaluated on the number of "conflicts" generated - the same metric used for 
    our genetic_algorithm() evaluation. 


"""
    
    
    