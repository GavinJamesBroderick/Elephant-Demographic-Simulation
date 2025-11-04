# Stephanie Taylor
# Fall 2015 CS151 (Science)
# Project 5
# This module tests the cullElephants function in elephant.py
# Call it like this:
#    python3 test_cullElephants.py
# Because I have seeded the random number generator, the output will be identical every time you run it. 
# If you would like it to change from run to run, then comment out the call to random.seed.
# You should see:

# Test 1
#We needed to cull 0 elephants and 0 elephants were culled
#Out of 0 calves before culling, approximately 0 should remain after culling. 0 remain.

#Test 2
#We needed to cull 1000 elephants and 1000 elephants were culled
#Out of 1000 calves before culling, approximately 909 should remain after culling. 919 remain.

#Test 3
#We needed to cull 10000 elephants and 10000 elephants were culled
#Out of 10000 calves before culling, approximately 5000 should remain after culling. 5002 remain.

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


def testCulling(parameters, overrun):

    # Create a new, undarted population
    population = []
    for i in range(parameters[IDXCarryingCapacity]):
        # Create the carrying capacity size population of adult elephants.
        population.append(
            elephant.newElephant(
                 parameters, random.randint(parameters[IDXJuvenileAge] + 1, parameters[IDXMaximumAge])
            ))
        
    for i in range(overrun):
        # Create the overrun of calves and append them to the population.
        population.append(
            elephant.newElephant(
                parameters, 1)
            )


    (population, numCulled) = elephant.cullElephants(parameters, population)

    print(
        f"We needed to cull {overrun} elephants and {numCulled} elephants were culled"
    )



    # If the population has been properly culled, there will still be calves.
    numCalves = 0
    for e in population:
        if e[IDXAge] == 1:
            numCalves += 1
    print(
        f"Out of {overrun} calves before culling, approximately {int(
                (
                    1 - float(overrun) / (parameters[IDXCarryingCapacity] + overrun)
                )
                * overrun
            )} should remain after culling. {numCalves} remain."
                )
    

def main():
    random.seed(0)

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

    # Test the function with a population overrun of 0 calves
    # Why calves you ask? Because they are easy to detect in the shuffled list
    print("Test 1")
    testCulling(parameters, 0)

    # Test the function with a population overrun of 1000 calves
    print("\nTest 2")
    testCulling(parameters, 1000)

    # Test the function with a population overrun of 10000
    print("\nTest 3")
    testCulling(parameters, 10000)


if __name__ == "__main__":
    main()
