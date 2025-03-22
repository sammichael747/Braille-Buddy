import RPi.GPIO as GPIO
from gpiozero import DistanceSensor
import time

# Define GPIO pins for each dot
PIN1 = 17 
PIN2 = 27
PIN3 = 6
PIN4 = 23
PIN5 = 12
PIN6 = 19


# Put all pins in a list for easy access
ALL_PINS = [PIN1, PIN2, PIN3, PIN4, PIN5, PIN6]

# Set up GPIO 
GPIO.setmode(GPIO.BCM)
GPIO.setup(ALL_PINS, GPIO.OUT, initial=GPIO.LOW)

# Set up ultrasonic sensor
ultrasonic = DistanceSensor(echo=5, trigger=25)

def turn_on_all_pins():
    """Turn on all pins"""
    for pin in ALL_PINS:
        GPIO.output(pin, GPIO.HIGH)
        time.sleep(0.5)
        GPIO.output(pin, GPIO.LOW)

def turn_off_all_pins():
    """Turn off all pins"""
    for pin in ALL_PINS:
        GPIO.output(pin, GPIO.LOW)
        

def main():
    try:
        print("Starting ultrasonic sensor test")
        print("Move your hand in front of the sensor to actuate pins")
        print("Press Ctrl+C to exit")
        
        while True:
            if ultrasonic.in_range:
                print("Object detected - Pins ON")
                turn_on_all_pins()
            else:
                print("No object detected - Pins OFF")
                turn_off_all_pins()
            
            time.sleep(0.1)  # Small delay to prevent CPU overload
            
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    except Exception as e:
        print(f"\nError during test: {e}")
    finally:
        # Clean up
        turn_off_all_pins()
        GPIO.cleanup()
        print("GPIO pins cleaned up")

if __name__ == "__main__":
    main()
