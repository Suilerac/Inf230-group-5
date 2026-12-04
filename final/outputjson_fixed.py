
import mariadb
import sys
from rdflib import Graph, Namespace, Literal
from rdflib.namespace import RDF, RDFS, XSD

# Database connection
try:
    conn = mariadb.connect(
        user="inf230g15",
        password="inf230g15",
        host="localhost",
        port=3306,
        database="inf230g15"
    )

    print("Connected to database")

except mariadb.Error as e:
    print(f"Error: {e}")
    sys.exit(1)


cur = conn.cursor()

# Retrieve SQL data
cur.execute("SELECT * FROM PhysicalThing")
physical_thing = cur.fetchall()

cur.execute("SELECT * FROM Measurement")
measurements = cur.fetchall()

cur.execute("SELECT * FROM SIMeasurement")
SI_measurement = cur.fetchall()

cur.execute("SELECT * FROM HasMeasurement")
has_measurement = cur.fetchall()

cur.execute("SELECT * FROM MeasurementOf")
measurementOf = cur.fetchall()

# Create RDF graph and namespaces
g = Graph()

C = Namespace("https://home.bawue.de/~horsch/teaching/inf230/lab/skriftleg-levering.html#")
g.bind("c", C)

DATA = Namespace("https://home.bawue.de/~horsch/teaching/inf230/lab/data#")
g.bind("data", DATA)


# Create PhysicalThing instances
for row in physical_thing:
    physical_thing_id = row[0]
    thing_title = row[1]

    thing = DATA[f"PhysicalThing{physical_thing_id}"]

    # Class
    g.add((thing, RDF.type, C.PhysicalThing))

    # Name
    g.add((
        thing,
        C.Name,
        Literal(thing_title, datatype=XSD.string)
    ))

    # label
    g.add((
        thing,
        RDFS.label,
        Literal(thing_title)
    ))


unit_to_class = {
    "m":   C.Length,
    "kg":  C.Mass,
    "s":   C.Time,
    "A":   C.ElectricCurrent,
    "K":   C.Temperature,
    "mol": C.AmountOfSubstance,
    "cd":  C.LuminousIntensity,
}

# Create Measurement instances
measurement_props = {
    1: C.MeasuredValue,
    2: C.MinimumValue,
    3: C.MaximumValue,
    4: C.UncertaintyAbsolute,
    5: C.UncertaintyPercent,
    6: C.ErrorAbsolute,
    7: C.ErrorPercent,
}

for row in measurements:
    measurement = DATA[f"Measurement{row[0]}"]
    id = row[0]
    cur.execute("select * from SIMeasurement where Measurement_ID = ?", (id,))
    result = cur.fetchall()
    # Measurement is an SI Measurement
    if len(result) > 0:
        SIUnit = result[0][1]
        g.add((measurement, RDF.type, unit_to_class[SIUnit]))
        g.add((measurement, C.SIUnit, Literal(SIUnit, datatype=XSD.string)))
    # Measurement is not an SI measurement (never happens with our ABox)
    else:
        g.add((measurement, RDF.type, C.Measurement))

    for column, prop in measurement_props.items():
        if row[column] is not None:
            g.add((measurement, prop, Literal(row[column], datatype=XSD.float)))


# create measurmment of and has measurment relation
for row in measurementOf:
    measurement_id = row[0]
    physical_thing_id = row[1]

    measurement = DATA[f"Measurement{measurement_id}"]
    thing = DATA[f"PhysicalThing{physical_thing_id}"]

    # PhysicalThing has a measurement
    g.add((
        thing,
        C.HasMeasurement,
        measurement))

    # Measurement belongs to a physical thing
    g.add((
        measurement,
        C.MeasurementOf,
        thing))


# Export JSON-LD
g.serialize(
    destination="final/output.jsonld",
    format="json-ld",
    auto_compact=True)

conn.close()
