import os

import wpilib
import xrp
from magicbot import MagicRobot, feedback
from wpimath import Pose2d

import constants
from components.drivetrain import DriveTrain

os.environ["HALSIMXRP_HOST"] = "192.168.42.1"
os.environ["HALSIMXRP_PORT"] = "3540"


class MyRobot(MagicRobot):
    pose: Pose2d
    # Magic Components
    drivetrain: DriveTrain

    def createObjects(self) -> None:
        """Create motors and stuff here"""
        self.pose = Pose2d(0, 0, 0)

        left_motor = xrp.XRPMotor(constants.LEFT_MOTOR_ID)
        right_motor = xrp.XRPMotor(constants.RIGHT_MOTOR_ID)
        right_motor.set_inverted(constants.RIGHT_MOTOR_INVERTED)
        left_motor.set_inverted(constants.LEFT_MOTOR_INVERTED)
        right_encoder = wpilib.QuadratureEncoder(*constants.RIGHT_ENCODER_IDS)
        left_encoder = wpilib.QuadratureEncoder(*constants.LEFT_ENCODER_IDS)
        right_encoder.set_distance_per_pulse(constants.DISTANCE_PER_PULSE)
        left_encoder.set_distance_per_pulse(constants.DISTANCE_PER_PULSE)
        self.drivetrain_components = {
            "left_motor": left_motor,
            "right_motor": right_motor,
            "left_encoder": left_encoder,
            "right_encoder": right_encoder,
        }

    def teleopInit(self) -> None:
        """Called when teleop starts; optional"""

    def teleopPeriodic(self) -> None:
        """Called every cycle during teleop"""

    @feedback(key="pose")
    def get_pose(self) -> Pose2d:
        """Return the robot's pose"""
        return self.pose
