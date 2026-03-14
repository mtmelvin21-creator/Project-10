class dog:
    animal = "Dog"
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

Dog1 = dog("Max", "German Sheperd")
Dog2 = dog("Tom", "Golden Retriever")
print("The dog's name is {}, the dog's breed is {}".format(Dog1.name, Dog1.breed))
print("The dog's name is {}, the dog's breed is {}".format(Dog2.name, Dog2.breed))
