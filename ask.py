from knowledge import facts


def ask_who(relation, known_thing):
    answers = []
    for fact_relation, thing, other in facts:
        if fact_relation == relation and other == known_thing:
            answers.append(thing)
    return answers


def is_true(relation, thing, other):
    return (relation, thing, other) in facts


if __name__ == "__main__":
    print("Which places are academic spaces?")
    print(ask_who("is_a", "AcademicSpace"))

    print("Where can I get meals?")
    print(ask_who("offers", "Meals"))

    print("Does the Library offer Study?")
    print(is_true("offers", "Library", "Study"))

    print("Is the Cafeteria an academic space?")
    print(is_true("is_a", "Cafeteria", "AcademicSpace"))

    print("Which places have a 1 km route to the Library?")
    print(ask_who("one_km_to", "Library"))

    print("Is there a 1 km route from the Library to the Administration Block?")
    print(is_true("one_km_to", "Library", "Administration Block"))
