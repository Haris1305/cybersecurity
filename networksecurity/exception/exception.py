import sys
#from networksecurity.logger import logger


class CustomException(Exception):
    def __init__(self, message, error_detail: sys):
        super().__init__(message)
        self.error_detail = error_detail

    def __str__(self):
        return f"{self.error_detail}: {super().__str__()}"
    
if __name__ == "__main__":
    try:
        
        raise CustomException("This is a custom exception", sys)
    except CustomException as e:
        print(e)