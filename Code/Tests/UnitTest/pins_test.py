# Import functions from the original braille board script
from braille_mapping import turn_on, turn_off, clear_pins, PIN1, PIN2, PIN3, PIN4, PIN5, PIN6
import time

# Put all pins in a list for easy access
ALL_PINS = [PIN1, PIN2, PIN3, PIN4, PIN5, PIN6]

# Pin map for reference (same as in your main script)
pin_map = [
    [PIN1, PIN4],
    [PIN2, PIN5],
    [PIN3, PIN6]
]

def test_individual_pins():
    """Test each pin individually with a 1-second activation"""
    print("Testing individual pins...")
    
    for pin in ALL_PINS:
        print(f"Testing PIN {pin}")
        turn_on(pin)
        time.sleep(1)
        turn_off(pin)  # Ensure the pin is turned off after testing
        time.sleep(0.5)  # Small delay between tests
    
    print("Individual pin test complete")

def test_pin_combinations():
    """Test various combinations of pins"""
    print("Testing pin combinations...")
    
    # Test pairs of pins (representing each row)
    print("Testing rows...")
    for row in pin_map:
        print(f"Testing row: {row}")
        turn_on(row[0])
        turn_on(row[1])
        time.sleep(1.5)
        turn_off(row[0])
        turn_off(row[1])
        time.sleep(0.5)
    
    # Test columns of pins
    print("Testing columns...")
    # First column (pins 1, 2, 3)
    print("Testing first column (pins 1, 2, 3)")
    turn_on(PIN1)
    turn_on(PIN2)
    turn_on(PIN3)
    time.sleep(1.5)
    turn_off(PIN1)
    turn_off(PIN2)
    turn_off(PIN3)
    time.sleep(0.5)
    
    # Second column (pins 4, 5, 6)
    print("Testing second column (pins 4, 5, 6)")
    turn_on(PIN4)
    turn_on(PIN5)
    turn_on(PIN6)
    time.sleep(1.5)
    turn_off(PIN4)
    turn_off(PIN5)
    turn_off(PIN6)
    time.sleep(0.5)
    
    # Test some braille patterns
    
    # Letter 'A' (dot 1)
    print("Testing braille pattern for 'A' (dot 1)")
    turn_on(PIN1)
    time.sleep(1.5)
    turn_off(PIN1)
    time.sleep(0.5)
    
    # Letter 'B' (dots 1, 2)
    print("Testing braille pattern for 'B' (dots 1, 2)")
    turn_on(PIN1)
    turn_on(PIN2)
    time.sleep(1.5)
    turn_off(PIN1)
    turn_off(PIN2)
    time.sleep(0.5)
    
    # Letter 'C' (dots 1, 4)
    print("Testing braille pattern for 'C' (dots 1, 4)")
    turn_on(PIN1)
    turn_on(PIN4)
    time.sleep(1.5)
    turn_off(PIN1)
    turn_off(PIN4)
    time.sleep(0.5)

    # All pins on
    print("Testing all pins on")
    for pin in ALL_PINS:
        turn_on(pin)
    time.sleep(2)
    for pin in ALL_PINS:
        turn_off(pin)
    
    print("Pin combinations test complete")

def main():
    try:
        # Run the tests
        print("Starting Braille Board test sequence")
        print("-" * 40)
        
        test_individual_pins()
        print("-" * 40)
        
        test_pin_combinations()
        print("-" * 40)
        
        print("All tests completed successfully")
        
    except KeyboardInterrupt:
        print("Test interrupted by user")
    except Exception as e:
        print(f"Error during test: {e}")
    finally:
        # Make sure all pins are off
        for pin in ALL_PINS:
            turn_off(pin)
        print("All pins turned off")

if __name__ == "__main__":
    main()
