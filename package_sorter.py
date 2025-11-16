"""
FDE Package Sorting System
Robotic arm package dispatcher that sorts packages based on volume and mass.
"""

def sort(width, height, length, mass):
    """
    Sorts packages into STANDARD, SPECIAL, or REJECTED stacks.
    
    Args:
        width (float): Width of the package in centimeters
        height (float): Height of the package in centimeters
        length (float): Length of the package in centimeters
        mass (float): Mass of the package in kilograms
    
    Returns:
        str: Stack name - "STANDARD", "SPECIAL", or "REJECTED"
    
    Rules:
        - BULKY: volume >= 1,000,000 cm³ OR any dimension >= 150 cm
        - HEAVY: mass >= 20 kg
        - REJECTED: both bulky AND heavy
        - SPECIAL: either bulky OR heavy (but not both)
        - STANDARD: neither bulky nor heavy
    """
    # Calculate volume
    volume = width * height * length
    
    # Check if package is bulky using ternary operator
    is_bulky = True if (volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150) else False
    
    # Check if package is heavy using ternary operator
    is_heavy = True if mass >= 20 else False
    
    # Determine the stack using ternary operator
    return "REJECTED" if (is_bulky and is_heavy) else ("SPECIAL" if (is_bulky or is_heavy) else "STANDARD")


if __name__ == "__main__":
    # Example usage
    print("Example Package Classifications:")
    print("-" * 50)
    
    # Standard package
    print(f"Standard (50x50x50 cm, 10 kg): {sort(50, 50, 50, 10)}")
    
    # Bulky by volume
    print(f"Bulky by volume (100x100x100 cm, 10 kg): {sort(100, 100, 100, 10)}")
    
    # Bulky by dimension
    print(f"Bulky by dimension (150x50x50 cm, 10 kg): {sort(150, 50, 50, 10)}")
    
    # Heavy package
    print(f"Heavy (50x50x50 cm, 20 kg): {sort(50, 50, 50, 20)}")
    
    # Rejected (both bulky and heavy)
    print(f"Rejected (150x100x100 cm, 25 kg): {sort(150, 100, 100, 25)}")
