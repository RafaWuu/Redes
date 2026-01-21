from .config import Statistics, Connection
import socket


class TimeoutCalculator:
    def __init__(self, logger):
        self.times_measured = []
        self.prev_time = 0
        self.std_dev = 0
        self.logger = logger

    def update_timeout(self, time_measured, a_socket):
        if len(self.times_measured) >= Statistics.MIN_AMOUNT_OF_MEASUREMENTS:
            new_timeout = self.new_timeout(time_measured)
            # self.logger.info(f"New RTO: {new_timeout}")
            a_socket.settimeout(new_timeout)
        else:
            self.times_measured.append(time_measured)
            if (
                len(self.times_measured)
                == Statistics.MIN_AMOUNT_OF_MEASUREMENTS
            ):
                new_timeout = self.calculate_avg_std()
                a_socket.settimeout(new_timeout)

    def new_timeout(self, time_measured):
        self.prev_time = (
            Statistics.NEW_MEASURE_WEIGHT * time_measured
            + (1 - Statistics.NEW_MEASURE_WEIGHT) * self.prev_time
        )
        self.std_dev = (
            Statistics.NEW_STD_DEV_WEIGHT * abs(time_measured - self.prev_time)
            + (1 - Statistics.NEW_STD_DEV_WEIGHT) * self.std_dev
        )
        new_time_out = self.prev_time + (
            self.std_dev * Statistics.AMOUNT_OF_STD_DEV
        )
        return max(
            min(Connection.MAX_TIME_OUT, new_time_out), Connection.MIN_TIME_OUT
        )

    def calculate_avg_std(self):
        total_time = sum(self.times_measured)
        avg = total_time / len(self.times_measured)
        for measurement in self.times_measured:
            self.std_dev += (measurement - avg) ** 2
        self.std_dev = (self.std_dev / (len(self.times_measured) - 1)) ** 0.5
        return avg + max(
            Connection.MIN_TIME_OUT,
            self.std_dev * Statistics.AMOUNT_OF_STD_DEV,
        )
