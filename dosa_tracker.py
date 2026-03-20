"""Dosa Tracker
A simple class to track the number of dosas made and eaten."""


class DosaTracker:
    def __init__(self):
        self.dosas_made = 0
        self.dosas_eaten = 0

    def make_dosa(self, count=1):
        self.dosas_made += count
        print(f"Made {count} dosa(s). Total dosas made: {self.dosas_made}")

    def eat_dosa(self, count=1):
        if count > self.dosas_made - self.dosas_eaten:
            print("Not enough dosas available to eat.")
            return
        self.dosas_eaten += count
        print(f"Ate {count} dosa(s). Total dosas eaten: {self.dosas_eaten}")

    def get_status(self):
        print(f"Total dosas made: {self.dosas_made}")
        print(f"Total dosas eaten: {self.dosas_eaten}")
        print(f"Dosas remaining: {self.dosas_made - self.dosas_eaten}")



# Example usage
if __name__ == "__main__":    
    tracker = DosaTracker()
    tracker.make_dosa(5)
    tracker.eat_dosa(2)
    tracker.get_status()
    tracker.eat_dosa(4)  
    tracker.get_status()
