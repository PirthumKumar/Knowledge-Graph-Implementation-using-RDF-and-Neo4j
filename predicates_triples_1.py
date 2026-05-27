# Convert the paragraph into predicates/triples.
paragraph = """
Ali is a student of DHA Suffa University.
He studies Computer Science.
Ali knows Ahmed.
Ahmed works at TechSoft.
"""
# Formate is subject , predicate , obj
triples = [
    ("Ali" , "isA" , "Student"),
    ("Ali" , "studentOf" , "DHA Suffa University"),
    ("Ali" , "studies" , "Computer Science"),
    ("Ali" , "knows" , "Ahmed"),
    ("Ahmed" , "workAt" , "TeachSoft"),
    ("Ahmed" , "isA" , "Employee"),
    ("DHA Suffa University" , "isA" , "University"),
    ("TeachSoft" , "isA" , "Company"),
    ("Computer Sciecne" , "isA" , "Program") 
]
print("-----Paragraph--------")
print(paragraph)
print("------------------------")

print(" ")
print("Predicates / Triples:")
for subject , predicate , obj in triples:
    print(f"({subject} , {predicate} , {obj} )")


