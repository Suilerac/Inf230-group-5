import mariadb
import sys


def get_rows(filepath: str) -> list:
    """
    Processes a CSV file and returns a list of strings
    where the strings are the rows of the CSV file
    given in a SQL friendly syntax for\n
    INSERT INTO *table* VALUES *row*

    :param filepath: String of the relative path of the CSV file
    """
    rows = []  # List of SQL friendly value strings
    with open(filepath, 'r') as file:
        file.readline()  # Header
        lines = file.readlines()
        # Goes through each line in the CSV file
        # Builds a string of each line in the format
        # (val1, val2, val3, ..., valn)
        for line in lines:
            line = line.strip().split(',')
            row = "("
            for item in line[:-1]:
                row += f'{item}, '
            row += f'{line[-1]})'
            rows.append(row)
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
PhysicalThing  = get_rows('final epic super duper correct improved ontology/PhysicalThing.csv' )
measurements   = get_rows('final epic super duper correct improved ontology/Measurement.csv'  )
SIMeasurment   = get_rows('final epic super duper correct improved ontology/SIMeasurement.csv' )
hasMeasurement = get_rows('final epic super duper correct improved ontology/HasMeasurement.csv')
MeasurementOf  = get_rows('final epic super duper correct improved ontology/MeasurementOf.csv'  )

print("--------------------------------------------- PhysicalThing ---------------------------------------------")
for row in PhysicalThing:
    cur.execute(f"insert into PhysicalThing values {row};")
    print(f"Inserted {row} into PhysicalThing")

print("--------------------------------------------- Measurements ---------------------------------------------")
for row in measurements:
    cur.execute(f"insert into Measurement values {row};")
    print(f"Inserted {row} into measurements")


print("--------------------------------------------- SIMeasurement ---------------------------------------------")
for row in SIMeasurment:
    cur.execute(f"insert into SIMeasurement values {row};")
    print(f"Inserted {row} into hasMeasurement")

print("--------------------------------------------- hasMeasurement ---------------------------------------------")
for row in hasMeasurement:
    cur.execute(f"insert into HasMeasurement values {row};")
    print(f"Inserted {row} into hasMeasurement")

print("--------------------------------------------- MeasurementOf ---------------------------------------------")
for row in MeasurementOf:
    cur.execute(f"insert into MeasurementOf values {row};")
    print(f"Inserted {row} into MeasurementOf")


print(SIMeasurment)
conn.commit() # <---------------- This god damn line
conn.close()
