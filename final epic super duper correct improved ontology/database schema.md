PhysicalThing(<u>ID</u>, Name)

Measurement(<u>ID</u>, Measured_Value, Bound_Value, Maximum_Value, Minimum_Value, Uncertainty_Absolute, Uncertainty_Percent, Error_Absolute
Error_Percent)

SIMeasurement(<u>ID</u>[Measurement.ID], SIUnit)

AmountOfSubstance(<u>ID</u>[SIMeasurement.ID])

Length(<u>ID</u>[SIMeasurement.ID])

Mass(<u>ID</u>[SIMeasurement.ID])

Time(<u>ID</u>[SIMeasurement.ID])

ElectricCurrent(<u>ID</u>[SIMeasurement.ID])

Temperature(<u>ID</u>[SIMeasurement.ID])

LuminousIntensity(<u>ID</u>[SIMeasurement.ID])

HasMeasurement(<u>PhysicalThing_ID</u>[PhysicalThing.ID], <u>Measurement_ID</u>[Measurement.ID])

MeasurementOf(<u>Measurement_ID</u>[Measurement.ID], <u>PhysicalThing_ID</u>[PhysicalThing.ID])
