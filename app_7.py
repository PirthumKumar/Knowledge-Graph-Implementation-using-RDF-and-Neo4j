# Retrieve the answer of the query from NEO 4j and show the answer on the front end using Next,js or any of your proffered framework 
# Retrieve answer from Neo4j and show on frontend using Flask

from flask import Flask, render_template_string
from neo4j import GraphDatabase

app = Flask(__name__)

# Neo4j connection details
URI = "neo4j://127.0.0.1:7687"
USERNAME = "neo4j"
PASSWORD = "12345678"   # Change this if your Neo4j password is different

driver = GraphDatabase.driver(URI, auth=(USERNAME, PASSWORD))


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


HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Knowledge Graph Query Result</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f6f8;
            margin: 0;
            padding: 40px;
        }

        .container {
            max-width: 1000px;
            margin: auto;
            background-color: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0px 4px 15px rgba(0,0,0,0.1);
        }

        h1 {
            color: #222;
            text-align: center;
        }

        h2 {
            color: #333;
            margin-top: 30px;
        }

        pre {
            background-color: #1e1e1e;
            color: #00ff99;
            padding: 20px;
            border-radius: 8px;
            overflow-x: auto;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin-top: 25px;
        }

        th {
            background-color: #222;
            color: white;
            padding: 12px;
        }

        td {
            padding: 12px;
            border: 1px solid #ddd;
            text-align: center;
        }

        tr:nth-child(even) {
            background-color: #f2f2f2;
        }

        .success {
            background-color: #e7f8ec;
            color: #137333;
            padding: 15px;
            border-radius: 8px;
            margin-top: 20px;
            font-weight: bold;
            text-align: center;
        }
    </style>
</head>

<body>
    <div class="container">
        <h1>Knowledge Graph Query Result</h1>

        <div class="success">
            Answer retrieved successfully from Neo4j database
        </div>

        <h2>SPARQL Query</h2>
        <pre>{{ sparql_query }}</pre>

        <h2>Equivalent Neo4j Cypher Query</h2>
        <pre>{{ cypher_query }}</pre>

        <h2>Answer From Neo4j</h2>

        <table>
            <tr>
                <th>Student</th>
                <th>University</th>
                <th>Program</th>
                <th>Friend</th>
                <th>Friend Works At</th>
            </tr>

            {% for row in results %}
            <tr>
                <td>{{ row.student }}</td>
                <td>{{ row.university }}</td>
                <td>{{ row.program }}</td>
                <td>{{ row.friend }}</td>
                <td>{{ row.company }}</td>
            </tr>
            {% endfor %}
        </table>
    </div>
</body>
</html>
"""


def fetch_answer_from_neo4j(tx):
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


@app.route("/")
def home():
    with driver.session() as session:
        results = session.execute_read(fetch_answer_from_neo4j)

    return render_template_string(
        HTML_PAGE,
        results=results,
        sparql_query=SPARQL_QUERY,
        cypher_query=CYPHER_QUERY
    )


if __name__ == "__main__":
    app.run(debug=True)