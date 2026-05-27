# Step 04: Validate RDF/XML file using XSD

from lxml import etree

# File names
xml_file = "knowledge_graph.rdf"
xsd_file = "knowledge_graph_schema_4a.xsd"

try:
    # Read XSD schema
    with open(xsd_file, "rb") as schema_file:
        schema_doc = etree.parse(schema_file)
        schema = etree.XMLSchema(schema_doc)

    # Read RDF/XML file
    with open(xml_file, "rb") as xml:
        xml_doc = etree.parse(xml)

    # Validate XML using XSD
    is_valid = schema.validate(xml_doc)

    if is_valid:
        print("Validation successful!")
        print("knowledge_graph.rdf is valid according to knowledge_graph_schema.xsd")
    else:
        print("Validation failed!")
        print("Errors:")
        for error in schema.error_log:
            print(error.message)

except FileNotFoundError as e:
    print("File not found:", e)

except etree.XMLSyntaxError as e:
    print("XML syntax error:", e)

except etree.XMLSchemaParseError as e:
    print("XSD schema error:", e)