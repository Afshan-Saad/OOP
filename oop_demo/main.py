from oop_demo.shapes import Rectangle, Circle
from oop_demo.person import Person, Student


def main():
    shapes = [Rectangle(5, 3), Circle(2.5)]
    print("Shape demo")
    for shape in shapes:
        print(shape.describe())

    print("\nPerson demo")
    people = [Person("Aisha", 28), Student("Bilal", 22, "S1023")]
    for person in people:
        print(person.greet())

    print("\nPolymorphism demo")
    for shape in shapes:
        print(f"{shape._name} area => {shape.area():.2f}")


if __name__ == "__main__":
    main()
