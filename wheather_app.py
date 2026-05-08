import requests
class Weather:
    def __init__(self,Division):
        self.Division=Division
        url=f"http://api.weatherapi.com/v1/current.json?key=347c20b892c44f9d8e4164827260605&q={self.Division}&aqi=no"
        self.__data=(requests.get(url)).json()
    def tempreture(self):
        print(f"Tempreture : {self.__data["current"]['temp_c']} Celsius")
        print(f"Tempreture : {self.__data["current"]['temp_f']} Fahrenheit")
    def wind_speed(self):
        print(f"Wind Speed : {self.__data["current"]['wind_kph']} Kilometers")
        print(f"Wind Speed : {self.__data["current"]['wind_mph']} Miles")
    def condition(self):
        print(f"Current Condition :{self.__data["current"]["condition"]["text"]}")
    def wind_direction(self):
        print(f"Wind Direction : {self.__data["current"]['wind_dir']}")
