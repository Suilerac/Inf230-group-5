PhysicalThing(<u>ID</u>, Name)

Measurement(<u>ID</u>, Measured_Value, Minimum_Value, Maximum_Value, Uncertainty_Absolute, Uncertainty_Percent, Error_Absolute
Error_Percent)

SIMeasurement(<u>ID</u>[Measurement.ID], SIUnit)

HasMeasurement(<u>PhysicalThing_ID</u>[PhysicalThing.ID], <u>Measurement_ID</u>[Measurement.ID])

MeasurementOf(<u>Measurement_ID</u>[Measurement.ID], <u>PhysicalThing_ID</u>[PhysicalThing.ID])
