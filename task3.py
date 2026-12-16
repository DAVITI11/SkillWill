class car:
    def __init__(self, brand : str, model : str, production_year : int, color : str, horse_power : int, is_sport_car = False):
        self.__brand = brand
        self.__model = model
        self.__production_year = production_year
        self.__color = color
        self.__horse_power = horse_power
        self.__is_sprot_car = is_sport_car

    @property
    def brand(self):
        return self.__brand

    @brand.setter
    def brand(self, value):
        self.__brand = value

    @property
    def model(self):
        return self.__model

    @model.setter
    def model(self, value):
        self.__model = value

    @property
    def production_year(self):
        return self.__production_year

    @production_year.setter
    def production_year(self, value):
        self.__production_year = value

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, value):
        self.__color = value

    @property
    def horse_power(self):
        return self.__horse_power

    @horse_power.setter
    def horse_power(self, value):
        self.__horse_power = value

    @property
    def is_sport_car(self):
        return self.__is_sprot_car

    @is_sport_car.setter
    def is_sport_car(self, value):
        self.__is_sprot_car = value

    def change_color(self, new_color : str):
        
        if new_color == self.__color:
            return False
        
        else:
            self.__color = new_color
        
        return True

    def increase_horse_power(self, hp : int):
        
        if hp <= 0:
            return False
        
        self.__horse_power += hp
        
        return True