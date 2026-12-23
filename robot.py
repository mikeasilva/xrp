from magicbot import MagicRobot
from wpimath import Pose2d


class MyRobot(MagicRobot):
    pose: Pose2d

    def createObjects(self):
        """Create motors and stuff here"""
        self.pose = Pose2d(0, 0, 0)

    def teleopInit(self):
        """Called when teleop starts; optional"""

    def teleopPeriodic(self):
        """Called every cycle during teleop"""
