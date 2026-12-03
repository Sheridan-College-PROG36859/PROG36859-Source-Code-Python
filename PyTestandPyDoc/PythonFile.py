
# Random test
def check_name(name):
    print(f'Name passed in is: {name}')
    if name == 'Bob':
        return "We found Bob!"
    else:
        return "Bob not found"


if __name__ == "__main__":
    check_name("Bob")