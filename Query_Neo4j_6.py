# Fire the following query on Neo4j  using SPARQL query language .

from neo4j import GraphDatabase

# Neo4j connection details
URI = "neo4j://127.0.0.1:7687"
USERNAME = "neo4j"
PASSWORD = "12345678"   # Change this if your Neo4j password is different

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))


# SPARQL query version for assignment/report
SPARQL_QUERY = """
PREFIX ex: <http://example.org/kg/>

SELECT ?university ?program ?friend ?company
WHERE {
    ex:Ali ex:studentOf ?university .
    ex:Ali ex:studies ?program .
    ex:Ali ex:knows ?friend .
    ?friend ex:worksAt ?company .
}
"""


# Equivalent Neo4j Cypher query
# This is the query that will actually run on Neo4j
CYPHER_QUERY = """
MATCH (ali:Entity {name: "Ali"})-[:STUDENT_OF]->(university:Entity),
      (ali)-[:STUDIES]->(program:Entity),
      (ali)-[:KNOWS]->(friend:Entity)-[:WORKS_AT]->(company:Entity)
RETURN ali.name AS student,
       university.name AS university,
       program.name AS program,
       friend.name AS friend,
       company.name AS company
"""


def run_query(tx):
    result = tx.run(CYPHER_QUERY)

    answers = []

    for record in result:
        answers.append({
            "student": record["student"],
            "university": record["university"],
            "program": record["program"],
            "friend": record["friend"],
            "company": record["company"]
        })

    return answers


def main():
    print("SPARQL Query:")
    print("-" * 60)
    print(SPARQL_QUERY)

    print("\nEquivalent Cypher Query Running on Neo4j:")
    print("-" * 60)
    print(CYPHER_QUERY)

    with driver.session() as session:
        answers = session.execute_read(run_query)

    print("\nQuery Answer from Neo4j:")
    print("-" * 60)

    for answer in answers:
        print("Student:", answer["student"])
        print("University:", answer["university"])
        print("Program:", answer["program"])
        print("Friend:", answer["friend"])
        print("Friend works at:", answer["company"])
        print("-" * 60)

    driver.close()


if __name__ == "__main__":
    main()