# Store the Knowledge Graph in Graph database e.g NEO 4J .

from neo4j import GraphDatabase

# Neo4j connection details
# Use the same URI shown in your Neo4j Desktop
URI = "neo4j://127.0.0.1:7687"

# Default username is usually neo4j
USERNAME = "neo4j"

# Write the password you used while creating the Neo4j instance
PASSWORD = "12345678"


# Create Neo4j driver
driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))


# Knowledge Graph nodes
nodes = [
    {"name": "Ali", "type": "Student"},
    {"name": "Ahmed", "type": "Employee"},
    {"name": "DHA Suffa University", "type": "University"},
    {"name": "Computer Science", "type": "Program"},
    {"name": "TechSoft", "type": "Company"}
]


# Knowledge Graph relationships
relationships = [
    ("Ali", "STUDENT_OF", "DHA Suffa University"),
    ("Ali", "STUDIES", "Computer Science"),
    ("Ali", "KNOWS", "Ahmed"),
    ("Ahmed", "WORKS_AT", "TechSoft")
]


def clear_database(tx):
    """
    This function deletes previous graph data from Neo4j.
    It is useful when running the program again and again.
    """
    tx.run("MATCH (n) DETACH DELETE n")


def create_node(tx, name, node_type):
    """
    This function creates a node in Neo4j.
    MERGE is used to avoid duplicate nodes.
    """
    query = """
    MERGE (n:Entity {name: $name})
    SET n.type = $node_type
    """

    tx.run(query, name=name, node_type=node_type)


def create_relationship(tx, subject, relation, object_name):
    """
    This function creates relationships between nodes.
    Example:
    Ali STUDIES Computer Science
    """

    query = f"""
    MATCH (s:Entity {{name: $subject}})
    MATCH (o:Entity {{name: $object_name}})
    MERGE (s)-[:{relation}]->(o)
    """

    tx.run(query, subject=subject, object_name=object_name)


def show_graph(tx):
    """
    This function displays stored graph triples.
    """
    query = """
    MATCH (s:Entity)-[r]->(o:Entity)
    RETURN s.name AS subject, type(r) AS predicate, o.name AS object
    """

    result = tx.run(query)

    print("\nKnowledge Graph stored in Neo4j:")
    print("-" * 60)

    for record in result:
        print(f"({record['subject']}, {record['predicate']}, {record['object']})")


def main():
    try:
        with driver.session() as session:

            # Clear old data
            session.execute_write(clear_database)

            # Create all nodes
            for node in nodes:
                session.execute_write(create_node, node["name"], node["type"])

            # Create all relationships
            for subject, relation, object_name in relationships:
                session.execute_write(
                    create_relationship,
                    subject,
                    relation,
                    object_name
                )

            # Display graph
            session.execute_read(show_graph)

        print("\nKnowledge Graph stored successfully in Neo4j!")

    except Exception as error:
        print("Error while connecting or storing data in Neo4j:")
        print(error)

    finally:
        driver.close()


if __name__ == "__main__":
    main()