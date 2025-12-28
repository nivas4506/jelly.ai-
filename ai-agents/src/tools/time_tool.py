from datetime import datetime

class TimeTool:
    def get_current_time(self) -> str:
        """Returns the current time as a formatted string."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def get_current_date(self) -> str:
        """Returns the current date as a formatted string."""
        return datetime.now().strftime("%Y-%m-%d")