from math import pi

# IDs for motors, encoders, and other components
LEFT_MOTOR_ID = 1
RIGHT_MOTOR_ID = 2
LEFT_ENCODER_IDS = (4, 5)
RIGHT_ENCODER_IDS = (6, 7)
SERVO_ID = 4

# Motor inversion settings
RIGHT_MOTOR_INVERTED = True
LEFT_MOTOR_INVERTED = not RIGHT_MOTOR_INVERTED

# Port for controller
GAMEPAD_PORT = 0

# Encoder and drivetrain constants
PULSES_PER_REVOLUTION = 12.0
GEAR_RATIO = (30.0 / 14.0) * (28.0 / 16.0) * (36.0 / 9.0) * (26.0 / 8.0)  # 48.75:1
WHEEL_DIAMETER_MM = 60.0
WHEEL_DIAMETER_M = WHEEL_DIAMETER_MM / 1000.0
### Distance per pulse is pi * wheel diameter / pulses per revolution * gear ratio
DISTANCE_PER_PULSE = pi * WHEEL_DIAMETER_M / (PULSES_PER_REVOLUTION * GEAR_RATIO)
TRACK_WIDTH = 0.155  # Distance between left and right wheels in meters in meters
