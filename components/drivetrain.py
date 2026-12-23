from wpimath import Pose2d


class DriveTrain:
    encoder_based_heading: float
    pose: Pose2d

    def setup(self):
        """Setup the drivetrain"""
        self.encoder_based_heading = 0.0
        self.pose = Pose2d(0, 0, 0)

    def execute(self):
        """Drivetrain logic goes here"""

    def move(self, speed: float, rotation: float):
        """Move the robot with the given speed and rotation"""
