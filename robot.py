import os
from math import pi

import wpilib
import xrp
from magicbot import MagicRobot
from wpimath import Pose2d

import constants

os.environ["HALSIMXRP_HOST"] = "192.168.42.1"
os.environ["HALSIMXRP_PORT"] = "3540"


class MyRobot(MagicRobot):
    pose: Pose2d

    def createObjects(self):
        """Create motors and stuff here"""
        self.pose = Pose2d(0, 0, 0)

        left_motor = xrp.XRPMotor(constants.LEFT_MOTOR_ID)
        right_motor = xrp.XRPMotor(constants.RIGHT_MOTOR_ID)
        right_motor.set_inverted(constants.RIGHT_MOTOR_INVERTED)
        left_motor.set_inverted(constants.LEFT_MOTOR_INVERTED)
        right_encoder = wpilib.Encoder(*constants.RIGHT_ENCODER_IDS)
        left_encoder = wpilib.Encoder(*constants.LEFT_ENCODER_IDS)
        ### Distance per pulse is pi * wheel diameter / pulses per revolution * gear ratio
        distance_per_pulse = (
            pi
            * constants.WHEEL_DIAMETER
            / (constants.PULSES_PER_REVOLUTION * constants.GEAR_RATIO)
        )
        right_encoder.set_distance_per_pulse(distance_per_pulse)
        right_encoder.set_reverse_direction(True)
        left_encoder.set_distance_per_pulse(distance_per_pulse)
        self.drivetrain_components = {
            "left_motor": left_motor,
            "right_motor": right_motor,
            "left_encoder": left_encoder,
            "right_encoder": right_encoder,
        }
        # self.drivetrain_config = constants.DRIVETRAIN_CONFIG

    def teleopInit(self):
        """Called when teleop starts; optional"""

    def teleopPeriodic(self):
        """Called every cycle during teleop"""
