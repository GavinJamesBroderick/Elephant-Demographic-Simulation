# Stephanie Taylor
# Modified by: Allen Harper Spring 2024
# Fall 2015 CS151 (Science)
# Project 5
# This module tests the calcSurvival function in elephant.py
# Call it like this:
#    python test_calcSurvival.py
# Because I have seeded the random number generator, the output will be identical every time you run it. You should see:
# If you would like it to change from run to run, then comment out the call to random.seed.
# Out of 10000 calves, 8444 survive, leading to a survival rate of 0.844. It should be 0.850.
# Out of 10000 juveniles and adults, 9963 survive, leading to a survival rate of 0.996. It should be 0.996.
# Out of 10000 seniors, 2240 survive, leading to a survival rate of 0.224. It should be 0.200.
# Make the carrying capacity larger or smaller and observe the difference in the survival rate.

import elephant
import random


def main():
    #random.seed(0) # Comment out this line if you want different results each time you run the program.

    # Set default parameters
    dartingProbability = 0.0
    calvingInterval = 3.1
    juvenileAge = 12
    maximumAge = 60
    calfSurvivalProbability = 0.85
    adultSurvivalProbability = 0.996
    seniorSurvivalProbablity = 0.20
    carryingCapacity = 10000
    numberYears = 200

    parameters = [
        calvingInterval,
        dartingProbability,
        juvenileAge,
        maximumAge,
        calfSurvivalProbability,
        adultSurvivalProbability,
        seniorSurvivalProbablity,
        carryingCapacity,
        numberYears,
    ]

    # Create a list of size carryingCapacity of calves and test calcSurvival function
    population = []
    for i in range(carryingCapacity):
        e = elephant.newElephant(parameters, 1)
        population.append(e)

    new_population = elephant.calcSurvival(parameters, population)

    print(
        f"Out of {len(population)} calves, {len(new_population)} survive, leading to a survival rate of {float(len(new_population)) / len(population):.3f}. It should be {0.85:.3f}."
    )

    # Create a list of size carryingCapacity of adults and test calcSurvival function
    population = []
    for i in range(carryingCapacity):
        e = elephant.newElephant(parameters, random.randint(2, 60))
        population.append(e)

    new_population = elephant.calcSurvival(parameters, population)
    print(
        f"Out of {len(population)} adults, {len(new_population)} survive, leading to a survival rate of {float(len(new_population)) / len(population):.3f}. It should be {0.996:.3f}."
    )

    # Create a list of size carryingCapacity of seniors and test calcSurvival function
    population = []
    for i in range(carryingCapacity):
        e = elephant.newElephant(parameters, random.randint(61, 100))
        population.append(e)

    new_population = elephant.calcSurvival(parameters, population)
    print(
        f"Out of {len(population)} seniors, {len(new_population)} survive, leading to a survival rate of {float(len(new_population)) / len(population):.3f}. It should be {0.20:.3f}."
    )

if __name__ == "__main__":
    main()
