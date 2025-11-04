'''Elephant.py
Gavin Broderick
This Project models the population dynamics of elephants over a 50-year period,
accounting for natural growth, aging, and optional birth control via darting.

to run use Power with the prompt py elephant.py <darting_probability>
'''

import random
import sys
import matplotlib.pyplot as plt
random.seed(42)
# elephant.py

# Parameter indices 
IDXCalvingInterval = 0
IDXDartingProbability = 1
IDXJuvenileAge = 2
IDXMaximumAge = 3
IDXCalfSurvivalProbability = 4
IDXAdultSurvivalProbability = 5
IDXSeniorSurvivalProbability = 6
IDXCarryingCapacity = 7
IDXNumberYears = 8

def defaultParameters():
    """Returns a list of default simulation parameters"""
    return [
        3.1,   # [0] Calving interval
        0.0,   # [1] Darting probability
        12,    # [2] Juvenile age
        60,    # [3] Maximum age
        0.85,  # [4] Calf survival
        0.996, # [5] Adult survival
        0.2,   # [6] Senior survival
        1000,  # [7] Carrying capacity
        200     # [8] Simulation years
    ]


IDXSex = 0
IDXAge = 1
IDXMonthsPregnant = 2
IDXMonthsContraceptiveRemaining = 3


# Modify the simulate function
def simulate(darting_prob, parameters=None):
    """Run simulation and return population change rate"""
    if parameters is None:
        parameters = defaultParameters()
    
    parameters[IDXDartingProbability] = darting_prob
    original_years = parameters[IDXNumberYears]
    
    # Shorten simulation for optimization
    parameters[IDXNumberYears] = 50  
    results = runSimulation(parameters)
    parameters[IDXNumberYears] = original_years
    
    if len(results) < 2:
        return 0
    
    return (results[-1][0] - results[0][0]) / len(results)

def newElephant(parameters, age):
    """Create a new elephant with random sex and appropriate age."""
    sex = random.choice(['m', 'f'])
    return [
        sex,  # IDXSex
        age,  # IDXAge
        0,    # IDXMonthsPregnant
        0     # IDXMonthsContraceptiveRemaining
    ]

def initPopulation(parameters):
    """creat a population of elephants at carrying capacity."""
    population = []
    for _ in range(parameters[IDXCarryingCapacity]):
        age = random.randint(parameters[IDXJuvenileAge] + 1, parameters[IDXMaximumAge])
        population.append(newElephant(parameters, age))
    return population

def incrementAge(population):
    """age of all elephants by 1 year."""
    for elephant in population:
        elephant[IDXAge] += 1
    return population

def calcSurvival(parameters, population):
    """find which elephants survive to the next year."""
    new_population = []
    for elephant in population:
        age = elephant[IDXAge]
        
        #  if too old
        if age > parameters[IDXMaximumAge]:
            continue
            
        # Determine survival probability based on age
        if age == 1:  # Calf
            prob = parameters[IDXCalfSurvivalProbability]
        elif age <= parameters[IDXJuvenileAge]:  # Juvenile
            prob = parameters[IDXAdultSurvivalProbability]
        elif age <= parameters[IDXMaximumAge]:  # Adult
            prob = parameters[IDXAdultSurvivalProbability]
        else:  # Senior
            prob = parameters[IDXSeniorSurvivalProbability]
            
        if random.random() < prob:
            new_population.append(elephant)
            
    return new_population

def dartElephants(parameters, population):
    """contraceptive darting to adult females."""
    for elephant in population:
        if (elephant[IDXSex] == 'f' and 
            elephant[IDXAge] > parameters[IDXJuvenileAge] and 
            elephant[IDXAge] <= parameters[IDXMaximumAge] and
            elephant[IDXMonthsContraceptiveRemaining] == 0):
            
            if random.random() < parameters[IDXDartingProbability]:
                elephant[IDXMonthsContraceptiveRemaining] = 22
    return population

def cullElephants(parameters, population):
    """Reduce population to carrying capacity if needed."""
    carrying_capacity = parameters[IDXCarryingCapacity]
    current_size = len(population)
    num_to_cull = current_size - carrying_capacity
    
    if num_to_cull > 0:
        random.shuffle(population)
        return (population[:carrying_capacity], num_to_cull)
    return (population, 0)

def controlPopulation(parameters, population):
    """Apply population control through darting or culling."""
    if parameters[IDXDartingProbability] > 0:
        return (dartElephants(parameters, population), 0)
    else:
        return cullElephants(parameters, population)

def simulateMonth(parameters, population):
    """Simulate one month of pregnancies and births."""
    new_population = []
    calving_interval = parameters[IDXCalvingInterval]
    juvenile_age = parameters[IDXJuvenileAge]
    max_age = parameters[IDXMaximumAge]
    
    # Probability of conception each month
    prob_conception = 1.0 / (calving_interval * 12 - 22)
    
    for elephant in population:
        sex = elephant[IDXSex]
        age = elephant[IDXAge]
        months_pregnant = elephant[IDXMonthsPregnant]
        months_contraceptive = elephant[IDXMonthsContraceptiveRemaining]
        
        # Process females of reproductive age
        if sex == 'f' and juvenile_age < age <= max_age:
            if months_contraceptive > 0:
                elephant[IDXMonthsContraceptiveRemaining] -= 1
            elif months_pregnant > 0:
                if months_pregnant >= 22:  # Give birth
                    calf = newElephant(parameters, 1)
                    new_population.append(calf)
                    elephant[IDXMonthsPregnant] = 0
                else:
                    elephant[IDXMonthsPregnant] += 1
            elif random.random() < prob_conception:
                elephant[IDXMonthsPregnant] = 1
                
        new_population.append(elephant)
        
    return new_population

def simulateYear(parameters, population):
    """Simulate one year of population changes."""
    # Apply survival
    population = calcSurvival(parameters, population)
    
    # Age all elephants
    population = incrementAge(population)
    
    # Simulate 12 months
    for _ in range(12):
        population = simulateMonth(parameters, population)
    
    return population

def calcResults(parameters, population, numCulled):
    """Calculate population statistics."""
    calves = juveniles = adult_males = adult_females = seniors = 0
    
    for elephant in population:
        age = elephant[IDXAge]
        sex = elephant[IDXSex]
        
        if age == 1:
            calves += 1
        elif age <= parameters[IDXJuvenileAge]:
            juveniles += 1
        elif age <= parameters[IDXMaximumAge]:
            if sex == 'm':
                adult_males += 1
            else:
                adult_females += 1
        else:
            seniors += 1
            
    return [
        len(population),  # Total population
        calves,
        juveniles,
        adult_males,
        adult_females,
        seniors,
        numCulled
    ]

def runSimulation(parameters):
    """Run complete simulation s."""
    population = initPopulation(parameters)
    results = []
    
    print("\nYear\tPopulation\tCulled")
    print("-"*30)
    
    for year in range(parameters[IDXNumberYears]):
        # Apply population control
        population, numCulled = controlPopulation(parameters, population)
        
        # Simulate year
        population = simulateYear(parameters, population)
        
        # Calculate and store results
        year_results = calcResults(parameters, population, numCulled)
        results.append(year_results)
        
        # Print annual summary
        print(f"{year+1}\t{year_results[0]}\t\t{year_results[6]}")
        
        # Early termination if population crashes or explodes
        if year_results[0] == 0 or year_results[0] > 2 * parameters[IDXCarryingCapacity]:
            print(f"Early termination at year {year+1}")
            break
        
    return results

def defaultParameters():
    """Return default simulation parameters."""
    return [
        3.1,   # Calving interval
        0.0,   # Darting probability
        12,    # Juvenile age
        60,    # Maximum age
        0.85,  # Calf survival
        0.996, # Adult survival
        0.20,  # Senior survival
        1000,  # Carrying capacity
        200    # Number of years
    ]

def testSimulation():
    """Test the simulation with default parameters."""
    parameters = defaultParameters()
    results = runSimulation(parameters)
    
    # Print summary of first, middle, and last year
    years_to_print = [0, len(results)//2, -1]
    for year in years_to_print:
        data = results[year]
        print(f"Year {year}: Total={data[0]}, Calves={data[1]}, Adults={data[3]+data[4]}, Culled={data[6]}")


def plot_simulation_results(results):
    """
    extension Plot the total population and number of culled elephants over time.
    """
    years = list(range(1, len(results) + 1))
    total_population = [year_data[0] for year_data in results]
    calves = [year_data[1] for year_data in results]
    juveniles = [year_data[2] for year_data in results]
    adult_males = [year_data[3] for year_data in results]
    adult_females = [year_data[4] for year_data in results]
    seniors = [year_data[5] for year_data in results]
    culled = [year_data[6] for year_data in results]

    plt.figure(figsize=(12, 6))

    # Total population
    plt.plot(years, total_population, label='Total Population', linewidth=2)
    plt.plot(years, calves, label='Calves', linestyle='--')
    plt.plot(years, adult_females, label='Adult Females', linestyle='--')
    plt.plot(years, seniors, label='Seniors', linestyle='--')
    plt.plot(years, culled, label='Culled per Year', linestyle='dotted')

    plt.title("Elephant Population Over Time")
    plt.xlabel("Year")
    plt.ylabel("Number of Elephants")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
# In elephant.py
def simulate(darting_prob, parameters=None):
    """
    Run simulation with darting probability and return population change rate
    Returns: Positive = growing, Negative = shrinking, Zero = stable
    """
    # Use default parameters if none provided
    if parameters is None:
        parameters = defaultParameters()
    
    # Set darting probability in parameters (IDXDartingProbability = 1)
    parameters[1] = darting_prob
    
    # Store original simulation years (IDXNumberYears = 8)
    original_years = parameters[8]
    
    # Reduce simulation duration for optimization
    parameters[8] = 50  # Simulate 50 years instead of 200
    
    # Run simulation
    results = runSimulation(parameters)
    
    # Restore original year parameter
    parameters[8] = original_years
    
    # Calculate annual population change
    if len(results) < 2:
        return 0.0
    
    initial_pop = results[0][0]
    final_pop = results[-1][0]
    return (final_pop - initial_pop) / len(results)
def main(argv):
    '''Calls the functions and Check command-line arguments and prints results'''
    if len(argv) < 2:
        print("Usage: python3 elephant.py <darting_probability>")
        print("Example: python3 elephant.py 0.5")
        return

    # Set parameters with command-line darting probability
    parameters = [
        3.1,   # Calving interval
        float(argv[1]),  # Darting probability from command line
        12,    # Juvenile age
        60,    # Maximum age
        0.85,  # Calf survival
        0.996, # Adult survival
        0.20,  # Senior survival
        1000,  # Carrying capacity
        200    # Number of years
    ]
    
    # Run simulation
    print(f"\nRunning simulation with darting probability: {parameters[IDXDartingProbability]:.2f}")
    results = runSimulation(parameters)

    # Calculate averages
    num_years = len(results)
    averages = [
        sum(year[0] for year in results) / num_years,  # Total population
        sum(year[1] for year in results) / num_years,  # Calves
        sum(year[2] for year in results) / num_years,  # Juveniles
        sum(year[3] for year in results) / num_years,  # Adult males
        sum(year[4] for year in results) / num_years,  # Adult females
        sum(year[5] for year in results) / num_years,  # Seniors
        sum(year[6] for year in results) / num_years   # Culled/year
    ]

    # Print results
    print("\nSimulation Averages:")
    print(f"  Total Population: {averages[0]:.1f}")
    print(f"  Calves:           {averages[1]:.1f}")
    print(f"  Juveniles:        {averages[2]:.1f}")
    print(f"  Adult Males:      {averages[3]:.1f}")
    print(f"  Adult Females:    {averages[4]:.1f}")
    print(f"  Seniors:          {averages[5]:.1f}")
    print(f"  Culled/Year:      {averages[6]:.1f}")
    plot_simulation_results(results)
if __name__ == "__main__":
    random.seed(42)
    main(sys.argv)