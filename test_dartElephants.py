# Stephanie Taylor
# Modified by: Allen Harper Spring 2024
# Fall 2015 CS151 (Science)
# Project 5
# This module tests the dartElephants function in elephant.py
#
# Call it like this:
#    python3 test_dartElephants.py
# 

# Because I have seeded the random number generator, the output will be identical every time you run it. You should see:
# To see different output on each run, comment out the line that seeds the random number generator.
# You should see:
'''

Test 1: 0% darting probability
Out of 4981 adult female elephants, 0 are darted, leading to a percentage of 0.000. It should be 0.000.

Test 2: 50% darting probability
Out of 4872 adult female elephants, 2445 are darted, leading to a percentage of 0.502. It should be 0.500.

Test 3: 100% darting probability
Out of 5019 adult female elephants, 5019 are darted, leading to a percentage of 1.000. It should be 1.000.
'''

import elephant
import random


# Initializes the indices for the parameter list
IDXCalvingInterval = 0
IDXDartingProbability = 1
IDXJuvenileAge = 2
IDXMaximumAge = 3
IDXCalfSurvivalProbability = 4
IDXAdultSurvivalProbability = 5
IDXSeniorSurvivalProbability = 6
IDXCarryingCapacity = 7
IDXNumberYears = 8


# Initializes the indexes for the elephant list
IDXSex = 0
IDXAge = 1
IDXMonthsPregnant = 2
IDXMonthsContraceptiveRemaining = 3


def testDarting(parameters):

    population = []
    for i in range(parameters[IDXCarryingCapacity]):
        e = elephant.newElephant(
            parameters, random.randint(parameters[IDXJuvenileAge] + 1, parameters[IDXMaximumAge])
        )
        population.append(e)

    population = elephant.dartElephants(parameters, population)

    numberFemale = 0
    numberDarted = 0
    for e in population:
        if e[IDXSex] == "f":
            numberFemale += 1
            if e[IDXMonthsContraceptiveRemaining] == 22:
                numberDarted += 1

    print(
        f"Out of {numberFemale} adult female elephants, {numberDarted} are darted, leading to a percentage of {float(numberDarted) / numberFemale:.2f}. It should be {parameters[1]:.2f}."
    )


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

    # Test the function with a darting percentage of 50%
    print("Test 1: 0% darting probability")
    parameters[IDXDartingProbability] = 0.0
    testDarting(parameters)

    # Test the function with a darting percentage of 0%
    print("\nTest 2: 50% darting probability")
    parameters[IDXDartingProbability] = 0.5
    testDarting(parameters)

    # Test the function with a darting percentage of 100%
    print("\nTest 3: 100% darting probability")
    parameters[IDXDartingProbability] = 1.0
    testDarting(parameters)


if __name__ == "__main__":
    main()
