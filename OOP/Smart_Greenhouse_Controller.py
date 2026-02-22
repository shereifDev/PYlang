class actuator :

    def __init__(self,pin):
        self.pin = pin 
        self.__state = False    #private property  

    def turn_on (self):
        self.__state = True 
        print(f"Device on pin {self.pin} is now ON")

    def turn_off(self):
        self.__state = False
        print(f"Device on pin {self.pin} is now OFF")

    @property
    def get_state(self):
        return self.__state



class soilSensor:

    def __init__(self,pin):
        self.pin = pin 

    def get_reading(self):
        #simulate real readings
        import random
        return random.randint(20,80)
    

class waterPump(actuator):

    def __init__(self, pin ):
        super().__init__(pin)

    def startWatering(self):
        print("irrigiation starting successully on pin {}".format(self.pin))
        self.turn_on()


class greenHouseController:

    def __init__(self,sensor,pump,threshold = 30):
        self.sensor = sensor
        self.pump = pump
        self.threshold = threshold

    def runCheck (self):
         currentReading = self.sensor.get_reading()
         print(f"Current Moisture: {currentReading}%")
        
         if currentReading < self.threshold:
            print("Status: Soil too dry!")
            self.pump.turn_on()
         else:
            self.pump.turn_off()

        

    