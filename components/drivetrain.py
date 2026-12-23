import wpilib
from magicbot import feedback
from wpimath import Pose2d

import constants


class DriveTrain:
    pose: Pose2d
    components: dict

    def setup(self) -> None:
        """Setup the drivetrain"""
        self.heading = 0.0
        self.pose = Pose2d(0, 0, self.heading)
        self.speed = 0.0
        self.rotation = 0.0
        self.drive = wpilib.DifferentialDrive(*self.components)
        self.left_encoder = self.components["left_encoder"]
        self.right_encoder = self.components["right_encoder"]

    def execute(self) -> None:
        """Drivetrain logic goes here"""
        # Move the robot
        self.drive.arcade_drive(self.speed, self.rotation)
        # Estimate the robot's heading based on encoder values"""
        change_in_heading = (
            self.right_encoder.get_distance() - self.left_encoder.get_distance()
        ) / constants.TRACK_WIDTH
        self.heading += change_in_heading
        self.pose = Pose2d(self.pose.translation(), self.heading)

    def move(self, speed: float, rotation: float) -> None:
        """Move the robot with the given speed and rotation"""
        self.speed = speed
        self.rotation = rotation

    def stop(self) -> None:
        """Stop the robot"""
        self.speed = 0.0
        self.rotation = 0.0

    @feedback
    def velocity(self) -> float:
        """Return the velocity of the robot in miles per hour"""
        velocity_in_meters_per_second = (self.left_encoder.get_rate() + self.right_encoder.get_rate()) / 2.0
        return velocity_in_meters_per_second * 2.23694  # Convert to mph

    @feedback(key="is moving")
    def is_moving(self) -> bool:
        """Return True if the encoders indicate the robot is moving"""
        return (
            abs(self.left_encoder.get_rate()) > 0.01
            or abs(self.right_encoder.get_rate()) > 0.01
        )

    @feedback(key="pose")
    def get_pose(self) -> Pose2d:
        """Return the estimated pose"""
        return self.pose

    @feedback(key="heading")
    def get_heading(self) -> float:
        """Return the estimated heading"""
        return self.heading
