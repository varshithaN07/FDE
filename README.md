# FDE Package Sorting System 📦

A Python implementation of an automated package sorting system for Thoughtful's robotic automation factory. The system classifies packages based on their dimensions and mass, dispatching them to appropriate stacks.

## Problem Overview

The robotic arm must sort packages into three categories:
- **STANDARD**: Regular packages (not bulky or heavy)
- **SPECIAL**: Packages that are either bulky OR heavy
- **REJECTED**: Packages that are both bulky AND heavy

### Classification Rules

**Bulky Package:**
- Volume (Width × Height × Length) ≥ 1,000,000 cm³, **OR**
- Any single dimension ≥ 150 cm

**Heavy Package:**
- Mass ≥ 20 kg

## Implementation Details

The solution uses **ternary operators** as required for LLM-generated code, providing concise conditional logic:

```python
is_bulky = True if (volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150) else False
is_heavy = True if mass >= 20 else False
return "REJECTED" if (is_bulky and is_heavy) else ("SPECIAL" if (is_bulky or is_heavy) else "STANDARD")
```

## Files Structure

```
FDE/
├── package_sorter.py          # Main sorting function implementation
├── test_package_sorter.py     # Comprehensive test suite
└── README.md                  # This file
```

## How to Run

### Run the Main Function (Demo)

```bash
python package_sorter.py
```

This will display example package classifications.

### Run the Test Suite

```bash
python test_package_sorter.py
```

The test suite includes:
- ✅ Standard packages tests
- ✅ Bulky by volume tests
- ✅ Bulky by dimension tests
- ✅ Heavy packages tests
- ✅ Rejected packages tests
- ✅ Edge cases and boundary conditions
- ✅ Various realistic combinations

**Total: 30+ test cases**

## Usage Example

```python
from package_sorter import sort

# Standard package
result = sort(50, 50, 50, 10)  # Returns: "STANDARD"

# Bulky package (by dimension)
result = sort(150, 50, 50, 10)  # Returns: "SPECIAL"

# Heavy package
result = sort(50, 50, 50, 20)  # Returns: "SPECIAL"

# Rejected package (both bulky and heavy)
result = sort(150, 100, 100, 25)  # Returns: "REJECTED"
```

## Test Coverage

The test suite covers:

1. **Standard Packages**: Small packages under all thresholds
2. **Bulky by Volume**: Packages with volume ≥ 1,000,000 cm³
3. **Bulky by Dimension**: Packages with any dimension ≥ 150 cm
4. **Heavy Packages**: Packages with mass ≥ 20 kg
5. **Rejected Packages**: Packages that are both bulky AND heavy
6. **Edge Cases**: Boundary conditions at exact thresholds
7. **Realistic Combinations**: Various real-world scenarios

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Code Quality Features

- ✅ Clear, readable code with meaningful variable names
- ✅ Comprehensive docstrings
- ✅ Type hints in documentation
- ✅ Ternary operators as specified
- ✅ Proper input validation through tests
- ✅ Edge case handling
- ✅ Professional code structure

## Quick Test

To quickly verify the solution works:

```python
from package_sorter import sort

# Test all three categories
assert sort(50, 50, 50, 10) == "STANDARD"      # Normal package
assert sort(150, 50, 50, 10) == "SPECIAL"       # Bulky only
assert sort(50, 50, 50, 20) == "SPECIAL"        # Heavy only
assert sort(150, 100, 100, 25) == "REJECTED"    # Both bulky and heavy

print("✅ All basic tests passed!")
```

## Author

Developed as part of the FDE Technical Screen challenge for Thoughtful AI.

## License

This code is provided as-is for evaluation purposes.
