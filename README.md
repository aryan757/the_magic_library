# Dosa Tracker

Dosa Tracker is a simple Python class designed to keep track of the number of dosas made and eaten.

## Features
- **Make Dosas**: Increment the count of dosas made.
- **Eat Dosas**: Decrement from the available dosas, keeping track of total eaten.
- **Check Status**: View the total dosas made, total dosas eaten, and the currently available trailing balance.

## Usage

```python
from dosa_tracker import DosaTracker

# Initialize the tracker
tracker = DosaTracker()

# Make 5 dosas
tracker.make_dosa(5)

# Eat 2 dosas
tracker.eat_dosa(2)

# Check the current status
tracker.get_status()
```

## Running the Example
You can run the script directly to see the example usage in action:
```bash
python dosa_tracker.py
```
