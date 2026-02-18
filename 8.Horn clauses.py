
rules = [
    ("vertebrate(A)", ["mammal(A)"]),
    ("animal(A)", ["vertebrate(A)"]),
    ("bird(A)", ["vertebrate(A)", "flying(A)"])
]

facts = [
    'vertebrate("duck")',
    'flying("duck")',
    'mammal("cat")'
]



def unify(term, fact):
    """
    Unify a term with a fact.
    Returns a substitution dict if successful, else None
    """


    if "(" not in term:
        return {} if term == fact else None

    pred1, arg1 = term.split("(")
    arg1 = arg1.rstrip(")")

    pred2, arg2 = fact.split("(")
    arg2 = arg2.rstrip(")")

    if pred1 != pred2:
        return None


    if arg1.isalpha() and arg1[0].isupper():
        return {arg1: arg2}

    
    if arg1 == arg2:
        return {}

    return None



def backward_chain(goal, facts, rules, visited=None):
    if visited is None:
        visited = set()

    if goal in visited:
        return False

    visited.add(goal)


    for fact in facts:
        if unify(goal, fact) is not None:
            return True
    for head, body in rules:
        substitution = unify(head, goal)

        if substitution is not None:
            new_goals = []

            
            for b in body:
                if "(" in b:
                    pred, arg = b.split("(")
                    arg = arg.rstrip(")")

                    
                    if arg in substitution:
                        arg = substitution[arg]

                    new_goals.append(f"{pred}({arg})")
                else:
                    new_goals.append(b)

            
            if all(backward_chain(g, facts, rules, visited) for g in new_goals):
                return True

    return False



if __name__ == "__main__":
    print("Backward Chaining using Horn Clauses\n")

    while True:
        query = input('Enter the goal to prove: ')
        result = backward_chain(query, facts, rules)

        if result:
            print(f"✔ Goal '{query}' CAN be derived.\n")
        else:
            print(f"✘ Goal '{query}' CANNOT be derived.\n")

        cont = input("Try another goal? (y/n): ")
        if cont.lower() != 'y':
            break
