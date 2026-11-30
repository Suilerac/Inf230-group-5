PhysicalThing(<u>PhysicalThing_ID</u>, Name)

Measurement(<u>Measurement_ID</u>, Measured_Value, Minimum_Value, Maximum_Value, Uncertainty_Absolute, Uncertainty_Percent, Error_Absolute,
Error_Percent)

SIMeasurement(<u>Measurement_ID</u>[Measurement.Measurement_ID], SIUnit)

HasMeasurement(<u>PhysicalThing_ID</u>[PhysicalThing.PhysicalThing_ID], <u>Measurement_ID</u>[Measurement.Measurement_ID])

MeasurementOf(<u>Measurement_ID</u>[Measurement.Measurement_ID], <u>PhysicalThing_ID</u>[PhysicalThing.PhysicalThing_ID])
