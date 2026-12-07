# Before using Numpy you need to install it: pip install numpy
# This example also uses matplotlib and seaborn to display graphs
import numpy as np
from numpy import random 
import matplotlib.pyplot as plt
import seaborn as sns

def MatPlotScatter() :
    # data
    np.random.seed(3)
    x = 4 + np.random.normal(0, 2, 24)
    y = 4 + np.random.normal(0, 2, len(x))

    # size and color:
    sizes = np.random.uniform(15, 80, len(x))
    colors = np.random.uniform(15, 80, len(x))

    # plot
    fig, ax = plt.subplots()
    ax.scatter(x, y, s=sizes, c=colors, vmin=0, vmax=100)
    ax.set(xlim=(0, 8), xticks=np.arange(1, 8), ylim=(0, 8), yticks=np.arange(1, 8))
    plt.show()    
    pass

def MatPlotBar() :
    # data:
    x = 0.5 + np.arange(8)
    y = [4.8, 5.5, 3.5, 4.6, 6.5, 6.6, 2.6, 3.0]

    # plot
    fig, ax = plt.subplots()
    ax.bar(x, y, width=1, edgecolor="white", linewidth=0.7)
    ax.set(xlim=(0, 8), xticks=np.arange(1, 8), ylim=(0, 8), yticks=np.arange(1, 8))
    plt.show()


def NumpyArray():

    print(random.random()) # Single Random Float
    print(random.random(10)) # 1d array of 10 Random Floats
    print(random.random((10, 10))) # 2d array of [10][10] Random Floats
          
    rng = random.default_rng(12) # Create a random number generator with a seed (which is optional)
    print(rng.uniform(low=5, high=10))
    print(rng.uniform(low=5, high=10, size=10))
    print(rng.uniform(low=5, high=10, size=(10, 10)))

    arr1d = np.array([1, 2, 3, 4]) # Supply a 1d array
    print(arr1d)

    random_arr = np.array(random.normal(size=10)) # 1d array of random numbers using normal distribution
    print(random_arr)

    print(np.prod(random_arr)) # product of the array
    print(np.sum(random_arr)) # sum of the array
    print(np.average(random_arr)) # average of the array

    print(random_arr.ndim) # how many dimensions

    arr2d = np.array(([1, 2, 3, 4],[5, 6, 7, 8])) # Supply a 2d array
    print(arr2d)

    # [
    #     [0 0 0 0 0 0 0 0 0],
    #     [0 0 0 0 0 0 0 0 0]
    # ]
    arr2d = np.array([random.normal(size=10),random.normal(size=10)])
    print(len(arr2d))
    print(len(arr2d[0]))
    print(len(arr2d[1]))
    print(arr2d)
    print(arr2d[0])
    print(arr2d[1])
    print(arr2d[:,0])
    print(arr2d[:,1])

    arr = random.normal(size=1000)
    py_list = arr.tolist() # Convert an array to a list

    # use the random normal distribution to plot it
    # kde will generate a graph with a line and not bars
    sns.displot(arr, kind="kde") 
    plt.show()

    pass

if __name__ == "__main__":
    plt.style.use('_mpl-gallery')

    NumpyArray()

    MatPlotBar()

    MatPlotScatter()

    pass
