import mariadb
import sys
import csv
from rdflib import Graph, Namespace, Literal
from rdflib.namespace import RDF, RDFS, XSD


def get_rows(filepath: str) -> list:
    """
    Processes a CSV file and returns a list of strings
    where the strings are the rows of the CSV file
    given in a SQL friendly syntax for
    INSERT INTO *table* VALUES *row*

    :param filepath: String of the relative path of the CSV file
    """
    rows = []
    with open(filepath, 'r', newline='') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        rows = [tuple(record) for record in reader]
    return rows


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

cur.execute("SELECT VERSION()")
print(cur.fetchone())

############################## Data Ingest #################################

# Drop tables if they exist

cur.execute("""
    drop table if exists HasMeasurement;
    """)
cur.execute("""
    drop table if exists MeasurementOf;
    """)
cur.execute("""
    drop table if exists SIMeasurement;
    """)
cur.execute("""
    drop table if exists PhysicalThing;
    """)
cur.execute("""
    drop table if exists Measurement;
    """)

# Create Physical thing tables
cur.execute("""
    create table PhysicalThing(
        PhysicalThing_ID smallint,
        PhysicalThing_Name varchar(64),

        primary key(PhysicalThing_ID)
    );
    """)

# Create measurement table
cur.execute("""
    create table Measurement(
        Measurement_ID smallint,
        Measured_Value float,
        Minimum_Value float,
        Maximum_Value float,
        Uncertainty_Absolute float,
        Uncertainty_Percent float,
        Error_Absolute float,
        Error_Percent float,

        primary key(Measurement_ID)
    );
    """)

# create SIMeasurement table
cur.execute("""
    create table SIMeasurement(
        Measurement_ID smallint,
        SIUnit varchar(32),

        primary key(Measurement_ID),
        foreign key(Measurement_ID) references Measurement
    );
    """)

# create HasMeasurment table
cur.execute("""
    create table HasMeasurement(
        PhysicalThing_ID smallint,
        Measurement_ID smallint,

        primary key(PhysicalThing_ID, Measurement_ID),
        foreign key(PhysicalThing_ID) references PhysicalThing,
        foreign key(Measurement_ID) references Measurement
    );
    """)

#  create MeasurementOf table
cur.execute("""
    create table MeasurementOf(
        Measurement_ID smallint,
        PhysicalThing_ID smallint,

        primary key(Measurement_ID, PhysicalThing_ID),
        foreign key(Measurement_ID) references Measurement,
        foreign key(PhysicalThing_ID) references PhysicalThing
    );
    """)


print("------------------------------------------------ Getting rows ------------------------------------------------")
PhysicalThing  = get_rows("final/PhysicalThing.csv")
Measurement    = get_rows("final/Measurement.csv")
SIMeasurement  = get_rows("final/SIMeasurement.csv")
HasMeasurement = get_rows("final/HasMeasurement.csv")
MeasurementOf  = get_rows("final/MeasurementOf.csv")

print("----------------------------------------- Inserting rows ---------------------------------------------")

cur.executemany("insert into PhysicalThing values (?, ?)", PhysicalThing)
cur.executemany("insert into Measurement values (?, ?, ?, ?, ?, ?, ?, ?)", Measurement)
cur.executemany("insert into SIMeasurement values (?, ?)", SIMeasurement)
cur.executemany("insert into HasMeasurement values (?, ?)", HasMeasurement)
cur.executemany("insert into MeasurementOf values (?, ?)", MeasurementOf)

conn.commit()

############################## Data Extraction #################################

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
    cur.execute(f"select * from SIMeasurement where Measurement_ID = {id};")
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
