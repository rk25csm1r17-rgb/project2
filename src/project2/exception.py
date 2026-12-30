import traceback
from project2.logger import logging

def format_error_message(error: Exception) -> str:
    tb = traceback.extract_tb(error.__traceback__)[-1]
    return (
        f"Error occurred in python script [{tb.filename}] "
        f"line number [{tb.lineno}] "
        f"error message [{error}]"
    )

class CustomException(Exception):
    def __init__(self, error: Exception):
        self.error_message = format_error_message(error)
        super().__init__(self.error_message)

    def __str__(self) -> str:
        return self.error_message

if __name__ == '__main__':
    try:
        a = 1 / 0
    except Exception as error:
        logging.info("Divide by zero")
        raise CustomException(error)


