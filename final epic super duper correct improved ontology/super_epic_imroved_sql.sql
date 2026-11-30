drop database INF230G15;
create database INF230G15;
use INF230G15;

drop table if exists HasMeasurement;
drop table if exists MeasurementOf;
drop table if exists SIMeasurement;
drop table if exists PhysicalThing;
drop table if exists Measurement;

create table PhysicalThing(
    PhysicalThing_ID smallint,
    PhysicalThing_Name varchar(64),

    primary key(PhysicalThing_ID)
);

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

create table SIMeasurement(
    Measurement_ID smallint,
    SIUnit varchar(32),

    primary key(Measurement_ID),
    foreign key(Measurement_ID) references Measurement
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
);

insert into PhysicalThing values
    (1, "table"),
    (2, "room"),
    (3, "chair");

insert into Measurement values
    (1, 1.600, 1.599, 1.601, 0.001, 0.0625, 0.002, 0.125),
    (2, 0.800, 0.799, 0.801, 0.001, 0.125, 0.001, 0.125),
    (3, 0.750, 0.749, 0.751, 0.001, 0.13333, 0.001, 0.13333),
    (4, 25.0, 24.9, 25.1, 0.1, 0.4, 0.1, 0.4),
    (5, 4.00, 3.98, 4.02, 0.02, 0.5, 0.01, 0.25),
    (6, 3.00, 2.99, 3.01, 0.01, 0.33, 0.01, 0.33),
    (7, 295.15, 294,85, 295.45, 0.5, 0.169, 0.3, 0.102),
    (8, 5.00, 4.6, 5.4, 0.4, 8.0, 0.2, 4.0);

insert into SIMeasurement values
    (1, "m"),
    (2, "m"),
    (3, "m"),
    (4, "kg"),
    (5, "m"),
    (6, "m"),
    (7, "K"),
    (8, "kg");

insert into HasMeasurement values
    (1, 1),
    (1, 2),
    (1, 3),
    (1, 4),
    (2, 5),
    (2, 6),
    (2, 7),
    (3, 8);

insert into MeasurementOf values
    (1, 1),
    (2, 1),
    (3, 1),
    (4, 1),
    (5, 2),
    (6, 2),
    (7, 2),
<<<<<<< HEAD
    (8, 3)
;
=======
    (8, 3);
>>>>>>> b36e86dacbe83367e5239fde15f4f1b1b510e7cc
