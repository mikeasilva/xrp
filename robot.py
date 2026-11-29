"""
THE ROBOT CLASS (RobotPy 2027 alpha, XRP)

In an OpMode project, Robot extends wpilib.OpModeRobot instead of TimedRobot. The big idea:

* Robot  = things that exist for the WHOLE time the program runs (motors, sensors,
           controllers). It is constructed exactly once at startup.
* OpModes = the "programs" the driver picks from a drop-down on the Driver Station. Each one is
           its own class, and a brand-new instance is created every time one is selected.

There is no autonomousInit()/teleopPeriodic() here anymore. That per-mode code now lives in the
classes inside the "opmodes" folder.

HOW OPMODES GET FOUND: classes decorated with @wpilib.teleop / @wpilib.autonomous /
@wpilib.utility are discovered automatically at startup, so there is no registration code here.
(See the commented-out fallback in __init__ if discovery doesn't work on your alpha version.)
"""

import os

import telemetry
import wpilib
import wpimath
import xrp

import constants

os.environ["HALSIMXRP_HOST"] = "192.168.42.1"
os.environ["HALSIMXRP_PORT"] = "3540"


class Robot(wpilib.OpModeRobot):
    def __init__(self) -> None:
        # Always call the parent constructor first. This is also where decorated opmodes are
        # discovered and published to the Driver Station.
        super().__init__()

        # -------------------------------------------------------------------------------------
        # FALLBACK: explicit registration. If your RobotPy alpha doesn't auto-discover, register
        # the opmodes explicitly using RobotMode from hal.
        #
        # super().__init__(auto_discover=False)
        # from hal import RobotMode
        #
        # import opmodes
        #
        # self.add_opmode(
        #    opmodes.ArcadeTeleop, RobotMode.TELEOPERATED, "Arcade Drive", "Drive"
        # )
        # self.add_opmode(
        #    opmodes.DriveAndTurnAuto, RobotMode.AUTONOMOUS, "Drive and Turn", "Auto"
        # )
        # self.add_opmode(
        #    opmodes.MotorTest, RobotMode.UTILITY, "Motor Test", "Utility"
        # )
        # self.publish_opmodes()
        # -------------------------------------------------------------------------------------

        # -------------------------------------------------------------------------------------
        # Shared hardware. Opmodes borrow these through the Robot instance handed to their
        # constructors. Think of Robot as a "toolbox" every opmode reaches into.
        # -------------------------------------------------------------------------------------

        # Setup the XRP motors
        self.left_motor = xrp.XRPMotor(constants.Ids.LEFT_MOTOR)
        self.left_motor.set_inverted(constants.LEFT_INVERTED)
        self.right_motor = xrp.XRPMotor(constants.Ids.RIGHT_MOTOR)
        self.right_motor.set_inverted(constants.RIGHT_INVERTED)

        # Setup the drivetrain
        self.drive = wpilib.DifferentialDrive(self.left_motor, self.right_motor)

        # Setup the encoders
        self.left_encoder = wpilib.Encoder(*constants.Ids.LEFT_ENCODER)
        self.left_encoder.set_distance_per_pulse(constants.DISTANCE_PER_PULSE)
        self.right_encoder = wpilib.Encoder(*constants.Ids.RIGHT_ENCODER)
        self.right_encoder.set_distance_per_pulse(constants.DISTANCE_PER_PULSE)
        self.reset_encoders()

        # Setup the servo
        self.servo = xrp.XRPServo(constants.Ids.SERVO)
        # -----------------------------------------------------------------------------------------
        # Mechanism2d: a drawing of the servo arm that shows up on the dashboard
        # (Glass, Shuffleboard, Elastic, or the simulation GUI).
        #
        # Mechanism2d  = the canvas
        # Root         = a fixed point on the canvas (the arm's pivot)
        # Ligament     = a line segment attached to the root (the arm itself)
        # -----------------------------------------------------------------------------------------
        self.servo_mechanism = wpilib.Mechanism2d(1, 1)  # 1 x 1 canvas
        arm_root = self.servo_mechanism.get_root(
            "ArmPivot", 0.5, 0.5
        )  # pivot in the middle
        self.arm_ligament = arm_root.append_ligament(
            "Arm",
            constants.ARM_LENGTH,
            self.servo.get_angle()
            + constants.ARM_ANGLE_OFFSET,  # starting angle in degrees
            6,  # line width
        )

        # Setup the sensors
        self.rangefinder = xrp.XRPRangefinder()
        self.reflectance_sensor = xrp.XRPReflectanceSensor()
        self.gyro = xrp.XRPGyro()

        # Setup the on-board LED
        self.led = xrp.XRPOnBoardIO()
        self.led.set_led(False)  # Turn off the LED at startup

        # Setup the controller. The Gamepad class is a new, unified controller class that
        # replaces the XboxController and PS4Controller classes. It supports any USB gamepad,
        # including Xbox, PS4, and generic controllers. The Gamepad class is part of the 2027
        # RobotPy alpha release.
        self.controller = wpilib.Gamepad(constants.Ids.GAMEPAD)

        self.odometry = wpimath.DifferentialDriveOdometry(
            self._gyro_rotation(),
            self.left_encoder.get_distance(),
            self.right_encoder.get_distance(),
            wpimath.Pose2d(),  # start at the field origin, facing +x
        )

        self.display = wpilib.DriverStationDisplay
        self.field = wpilib.Field2d()

    # ------------------------------------------------------------------------------------------
    # Methods below run NO MATTER WHICH opmode is selected. All are optional overrides.
    # ------------------------------------------------------------------------------------------

    def driver_station_connected(self) -> None:
        """Called once, the first time the Driver Station connects."""
        print("Driver Station connected!")
        self.led.set_led(True)  # Turn on the LED when the DS connects

    def robot_periodic(self) -> None:
        """Called every loop (20 ms) regardless of enabled state or selected opmode."""
        # Update odometry, then draw the result
        pose_estimate = self.odometry.update(
            self._gyro_rotation(),
            self.left_encoder.get_distance(),
            self.right_encoder.get_distance(),
        )
        self.field.set_robot_pose(pose_estimate)
        # Keep the drawing in sync with the servo
        self.arm_ligament.set_angle(self.servo.get_angle() + constants.ARM_ANGLE_OFFSET)
        telemetry.log("mechanism/servo", self.servo_mechanism)
        telemetry.log("sensor/distance", self.rangefinder.get_distance())
        telemetry.log(
            "sensor/reflectance/left",
            self.reflectance_sensor.get_left_reflectance_value(),
        )
        telemetry.log(
            "sensor/reflectance/right",
            self.reflectance_sensor.get_right_reflectance_value(),
        )
        telemetry.log("sensor/gyro", self.gyro.get_angle())
        telemetry.log("field", self.field)

    def none_periodic(self) -> None:
        """Called every loop while NO opmode is selected (including when the DS is disconnected)."""
        self.led.set_led(False)  # Turn off the LED when no opmode is selected

    def _gyro_rotation(self) -> wpimath.Rotation2d:
        return wpimath.Rotation2d.from_degrees(self.gyro.get_angle())

    def reset_encoders(self) -> None:
        """Reset the encoders to zero."""
        self.left_encoder.reset()
        self.right_encoder.reset()


if __name__ == "__main__":
    wpilib.run(Robot)
