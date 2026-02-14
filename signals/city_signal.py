from signals.base_signal import TrafficSignal
from app_logger import logger
from config import (
    CITY_HIGH_TRAFFIC_TIME,
    CITY_LOW_GREEN_TIME,
    CITY_LOW_TRAFFIC_LIMIT
)

class CitySignal(TrafficSignal):

    def green_time(self) -> int:
        """
        Docstring for green_time
        
        :return: Green time
        :rtype: int
        """
        # this will return for how much time the signal has to be green based on number of vehicles 
        logger.info("Calculating green time for the city signal")
        if self._vehicle_count < CITY_LOW_TRAFFIC_LIMIT:
            return CITY_LOW_GREEN_TIME
        return CITY_HIGH_TRAFFIC_TIME
    
    def signal_type(self) -> str:
        """
        Docstring for signal_type

        :return: Type of Signal
        :rtype: str
        """
        return "City Signal"
    