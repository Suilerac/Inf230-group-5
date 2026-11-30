drop database INF230G15;
create database INF230G15;
use INF230G15;

create table PhysicalThing(
    PhysicalThing_ID smallint,
    PhysicalThing_Name varchar(64),

    primary key(PhysicalThing_ID)
);

create table Measurement(
    Measurement_ID smallint,
    Measured_Value float,
    Maximum_Value float,
    Minimum_Value float,
    Uncertainty_Absolute float,
    Uncertainty_Percent float,
    Error_Absolute float,
    Error_Percent float,

    primary key(Measurement_ID)
);

create table SIMeasurement(
    Measurement_ID smallint,
    SIUnit varchar(32),

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references Measurement
);

create table AmountOfSubstance(
    Measurement_ID smallint,

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references SIMeasurement
);

create table Length(
    Measurement_ID smallint,

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references SIMeasurement
);

create table Mass(
    Measurement_ID smallint,

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references SIMeasurement
);

create table Time(
    Measurement_ID smallint,

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references SIMeasurement
);

create table ElectricCurrent(
    Measurement_ID smallint,

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references SIMeasurement
);

create table Temperature(
    Measurement_ID smallint,

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references SIMeasurement
);

create table LuminousIntensity(
    Measurement_ID smallint,

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references SIMeasurement
);

create table HasMeasurement(
    PhysicalThing_ID smallint,
    Measurement_ID smallint,

    primary key(PhysicalThing_ID, Measurement_ID),
    foreign key(PhysicalThing_ID) references PhysicalThing,
    foreign key(Measurement_ID) references Measurement
);

create table MeasurementOf(
    Measurement_ID smallint,
    PhysicalThing_ID smallint,

    primary key(Measurement_ID, PhysicalThing_ID),
    foreign key(Measurement_ID) references Measurement,
    foreign key(PhysicalThing_ID) references PhysicalThing
)

insert into PhysicalThing values(
    (1, "table"),
    (2, "room")
)

insert into Measurement values(
    (1, 1.600, )
)
