from app_logger import logger

class SignalController:
    def operate(self, signal : str)-> None:
        """
        Docstring for operate
        
        :param signal: Type of Signal
        :type signal: str
        """
        logger.info(f"SignalContoller started for {signal.signal_type()}")
        time : int = signal.green_time()
        logger.info(f"{signal.signal_type()} ---> Green for {time} seconds")
        logger.info("SignalController operation completed")