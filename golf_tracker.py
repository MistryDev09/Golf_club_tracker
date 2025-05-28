import json
import os
from typing import Dict, List


class GolfClub:
    """Represents a golf club with distance tracking capabilities."""

    def __init__(self, name: str):
        self.name = name
        self.distances = []

    def add_distance(self, distance: float):
        """Add a distance measurement for this club."""
        self.distances.append(distance)

    def get_average_distance(self) -> float:
        """Calculate and return the average distance for this club."""
        if not self.distances:
            return 0.0
        return sum(self.distances) / len(self.distances)

    def get_distance_count(self) -> int:
        """Return the number of distance measurements recorded."""
        return len(self.distances)

    def clear_distances(self):
        """Clear all distance measurements for this club."""
        self.distances = []

    def to_dict(self) -> dict:
        """Convert club data to dictionary for saving."""
        return {
            'name': self.name,
            'distances': self.distances
        }

    @classmethod
    def from_dict(cls, data: dict):
        """Create a GolfClub instance from dictionary data."""
        club = cls(data['name'])
        club.distances = data['distances']
        return club


class GolfDistanceTracker:
    """Main class for tracking golf club distances."""

    def __init__(self):
        self.clubs: Dict[str, GolfClub] = {}

    def add_club(self, club_name: str):
        """Add a new club to the tracker."""
        if club_name not in self.clubs:
            self.clubs[club_name] = GolfClub(club_name)
            print(f"Added club: {club_name}")
        else:
            print(f"Club '{club_name}' already exists!")

    def remove_club(self, club_name: str):
        """Remove a club from the tracker."""
        if club_name in self.clubs:
            del self.clubs[club_name]
            print(f"Removed club: {club_name}")
        else:
            print(f"Club '{club_name}' not found!")

    def add_distance(self, club_name: str, distance: float):
        """Add a distance measurement for a specific club."""
        if club_name in self.clubs:
            self.clubs[club_name].add_distance(distance)
            print(f"Added distance {distance} yards to {club_name}")
        else:
            print(f"Club '{club_name}' not found! Add the club first.")

    def get_club_average(self, club_name: str) -> float:
        """Get the average distance for a specific club."""
        if club_name in self.clubs:
            return self.clubs[club_name].get_average_distance()
        else:
            print(f"Club '{club_name}' not found!")
            return 0.0

    def display_all_averages(self):
        """Display average distances for all clubs."""
        if not self.clubs:
            print("No clubs added yet!")
            return

        print("\n=== Golf Club Distance Averages ===")
        print(f"{'Club':<15} {'Avg Distance':<12} {'Shots':<6}")
        print("-" * 35)

        for club_name, club in sorted(self.clubs.items()):
            avg_dist = club.get_average_distance()
            shot_count = club.get_distance_count()
            print(f"{club_name:<15} {avg_dist:<12.1f} {shot_count:<6}")

    def list_clubs(self):
        """List all clubs in the tracker."""
        if not self.clubs:
            print("No clubs added yet!")
        else:
            print("Your clubs:", ", ".join(sorted(self.clubs.keys())))

    def save_to_file(self, filename: str):
        """Save club data to a JSON file."""
        data = {
            'clubs': {name: club.to_dict() for name, club in self.clubs.items()}
        }

        try:
            with open(filename, 'w') as f:
                json.dump(data, f, indent=2)
            print(f"Data saved to {filename}")
        except Exception as e:
            print(f"Error saving file: {e}")

    def load_from_file(self, filename: str):
        """Load club data from a JSON file."""
        if not os.path.exists(filename):
            print(f"File '{filename}' not found!")
            return

        try:
            with open(filename, 'r') as f:
                data = json.load(f)

            self.clubs = {}
            for name, club_data in data['clubs'].items():
                self.clubs[name] = GolfClub.from_dict(club_data)

            print(f"Data loaded from {filename}")
            self.list_clubs()
        except Exception as e:
            print(f"Error loading file: {e}")


def main():
    """Main function to run the golf distance tracker."""
    tracker = GolfDistanceTracker()

    print("=== Golf Distance Tracker ===")
    print("Commands:")
    print("  add_club <name>           - Add a new club")
    print("  remove_club <name>        - Remove a club")
    print("  add_distance <club> <dist> - Add distance for a club")
    print("  show_averages             - Show all club averages")
    print("  list_clubs                - List all clubs")
    print("  save <filename>           - Save data to file")
    print("  load <filename>           - Load data from file")
    print("  quit                      - Exit program")
    print()

    while True:
        try:
            command = input("Enter command: ").strip().split()
            if not command:
                continue

            cmd = command[0].lower()

            if cmd == 'quit':
                break
            elif cmd == 'add_club' and len(command) > 1:
                club_name = ' '.join(command[1:])
                tracker.add_club(club_name)
            elif cmd == 'remove_club' and len(command) > 1:
                club_name = ' '.join(command[1:])
                tracker.remove_club(club_name)
            elif cmd == 'add_distance' and len(command) >= 3:
                club_name = command[1]
                try:
                    distance = float(command[2])
                    tracker.add_distance(club_name, distance)
                except ValueError:
                    print("Please enter a valid distance number!")
            elif cmd == 'show_averages':
                tracker.display_all_averages()
            elif cmd == 'list_clubs':
                tracker.list_clubs()
            elif cmd == 'save' and len(command) > 1:
                filename = command[1]
                tracker.save_to_file(filename)
            elif cmd == 'load' and len(command) > 1:
                filename = command[1]
                tracker.load_from_file(filename)
            else:
                print("Invalid command or missing parameters!")

        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")

    print("Thanks for using Golf Distance Tracker!")


if __name__ == "__main__":
    main()