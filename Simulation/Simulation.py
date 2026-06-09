import numpy as np

class BalancingRobotSim:
    def __init__(self):
        self.angle = np.deg2rad(5)      # start tilted 5 degrees
        self.angular_velocity = 0.0

        self.dt = 0.02                  # 50 Hz simulation
        self.gravity_strength = 20.0
        self.motor_strength = 15.0
        self.damping = 0.5

    def reset(self):
        self.angle = np.deg2rad(np.random.uniform(-5, 5))
        self.angular_velocity = 0.0
        return self.get_state()

    def step(self, motor_command):
        """
        motor_command should be between -1 and +1
        -1 = drive backward
        +1 = drive forward
        """

        motor_command = np.clip(motor_command, -1, 1)

        # Gravity makes the robot fall away from upright
        gravity_effect = self.gravity_strength * np.sin(self.angle)

        # Motor tries to correct the angle
        motor_effect = -self.motor_strength * motor_command

        # Damping reduces oscillation slightly
        damping_effect = -self.damping * self.angular_velocity

        angular_acceleration = gravity_effect + motor_effect + damping_effect

        self.angular_velocity += angular_acceleration * self.dt
        self.angle += self.angular_velocity * self.dt

        return self.get_state()

    def get_state(self):
        return np.array([self.angle, self.angular_velocity])

    def has_fallen(self):
        return abs(self.angle) > np.deg2rad(30)