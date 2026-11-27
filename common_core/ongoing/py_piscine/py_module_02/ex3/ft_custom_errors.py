class GardenError(Exception):
    def __init__(self, message: str = "Unknown plant error"):
        self.message = message


class PlantError(GardenError):
    
    def __init__(self, message: str, num: int) -> None:
        super().__init__(message)
        self.num = num
    
    def convert_number(self):
        return int(self.num)
    

    except Exception:
        print(f'Caught Plant error: {self.num} is wiliting')

