# Before using Numpy you need to install it: pip install pandas

# Pandas works with datasets and makes it readable, manipulatable, analytical
import pandas as pd
import json
import matplotlib.pyplot as plt

def PandasExample():

    # using K/V we have a key followed by a dataset, the dataset needs to be
    # the same size
    dictionarySet = {
        'cars': ["BMW", "Volvo", "Ford"],
        'passings': [3, 7, 2]
    }
    print(pd.DataFrame(dictionarySet))

    print('-------------------------------')

    # Series are columns in a table
    dataset = [10, 7, 2]
    mydata = pd.Series(dataset)
    print(mydata) # access the first value
    print(mydata[0]) # access the first value
    print()
    mydata = pd.Series(dataset, index = ["x", "y", "z"])
    print(mydata)

    print('-------------------------------')

    # pandas usually works with multiple series and is represented in a dataframe
    # dataframes are 2d arrays of Series
    dictionarySet = {
        'cars': ["BMW", "Volvo", "Ford"],
        'passings': [3, 7, 2]
    }
    df = pd.DataFrame(dictionarySet)
    print(df)

    print('-------------------------------')

    # you can access a row through index
    print(df.loc[0])
    # access multiple row with a list
    print(df.loc[[0, 2]])

    print('-------------------------------')

    # You can change the index by providing a list
    df = pd.DataFrame(dictionarySet, index = ["Car 1", "Car 2", "Car 3"])
    print(df)

    print('-------------------------------')

    # pandas is great for reading data

    # Reading a csv
    df = pd.read_csv('./PythonModules/monsters.csv')
    print(df)
    # Writing a csv
    df.to_csv('./PythonModules/monsters_from_df.csv')

    print('-------------------------------')

    # Reading and writing a csv
    df = pd.read_json('./PythonModules/monsters.json')
    df.to_json('./PythonModules/monsters_from_df.json')

    # create a json string from the df, records creates a list of dictionaries 
    # result = df.to_json(orient="records")
    # parsed = json.loads(result)
    # with open("monsters.json", "w") as file:
    #     json.dump(parsed, file, indent=4)
    #     pass

    print('-------------------------------')

    # Cleaning up bad data. Here monsters_bad.csv has missing fields
    df = pd.read_csv('./PythonModules/monsters_bad.csv')
    print(df)

    # drop any that have NaN
    df.dropna(inplace=True)
    print(df)

    # Fix just a single column
    df = pd.read_csv('./PythonModules/monsters_bad.csv')
    df.fillna({"scariness": 5.0}, inplace=True)
    df.fillna({"maxHealth": 100}, inplace=True)
    df.dropna(inplace=True)
    print(df)

    # get the Mean, Median, and Mode for a column
    print(df['maxHealth'].mean())
    print(df['maxHealth'].median())
    print(df['maxHealth'].mode())

    df.plot()
    plt.show()

    df.plot(kind='scatter', x='maxHealth', y='scariness')
    plt.show()

    pass

if __name__ == "__main__":
    PandasExample()
    pass
