#!/usr/bin/env python3
"""
Digital Clock - Display current time in different timezones
A Python implementation of a world timezone clock
"""

import datetime
import pytz
from typing import Dict, List
import os
import sys


class WorldClock:
    """A class to manage and display world clocks for different timezones"""

    def __init__(self):
        """Initialize the world clock with default timezones"""
        self.timezones: Dict[str, str] = {
            'New York': 'America/New_York',
            'London': 'Europe/London',
            'Paris': 'Europe/Paris',
            'Dubai': 'Asia/Dubai',
            'Tokyo': 'Asia/Tokyo',
            'Sydney': 'Australia/Sydney',
            'Los Angeles': 'America/Los_Angeles',
            'Singapore': 'Asia/Singapore',
            'India': 'Asia/Kolkata',
            'São Paulo': 'America/Sao_Paulo',
            'Moscow': 'Europe/Moscow',
            'Bangkok': 'Asia/Bangkok',
        }
        self.use_24h_format = True

    def get_time_in_timezone(self, timezone_name: str) -> datetime.datetime:
        """
        Get current time in specified timezone

        Args:
            timezone_name: Timezone name (e.g., 'America/New_York')

        Returns:
            datetime object with timezone info
        """
        tz = pytz.timezone(timezone_name)
        return datetime.datetime.now(tz)

    def format_time(self, dt: datetime.datetime, use_24h: bool = True) -> str:
        """
        Format datetime object to string

        Args:
            dt: datetime object
            use_24h: True for 24-hour format, False for 12-hour format

        Returns:
            Formatted time string
        """
        if use_24h:
            return dt.strftime('%H:%M:%S')
        else:
            return dt.strftime('%I:%M:%S %p')

    def display_clocks(self, clear_screen: bool = True):
        """
        Display all timezone clocks

        Args:
            clear_screen: Whether to clear the console before displaying
        """
        if clear_screen and os.name == 'nt':
            os.system('cls')
        elif clear_screen:
            os.system('clear')

        print("\n" + "=" * 80)
        print(" " * 25 + "WORLD TIME DISPLAY")
        print("=" * 80)
        print(f"Format: {'24-Hour' if self.use_24h_format else '12-Hour'}")
        print(f"Updated: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 80 + "\n")

        # Display each timezone
        for city, timezone_name in self.timezones.items():
            try:
                local_time = self.get_time_in_timezone(timezone_name)
                formatted_time = self.format_time(local_time, self.use_24h_format)
                offset = local_time.strftime('%z')
                offset_formatted = f"{offset[:3]}:{offset[3:]}"

                # Create formatted output
                print(f"  {city:.<25} {formatted_time:>15}  (UTC{offset_formatted})")
            except pytz.exceptions.UnknownTimeZoneError:
                print(f"  {city:.<25} {'ERROR':>15}")

        print("\n" + "=" * 80)

    def display_local_time(self):
        """Display the local system time"""
        local_time = datetime.datetime.now()
        formatted = self.format_time(local_time, self.use_24h_format)
        print(f"\nYour Local Time: {formatted}")
        print("=" * 80 + "\n")

    def add_timezone(self, city: str, timezone_name: str) -> bool:
        """
        Add a custom timezone to the clock

        Args:
            city: Display name for the city/timezone
            timezone_name: Timezone name (e.g., 'Asia/Tokyo')

        Returns:
            True if added successfully, False otherwise
        """
        try:
            # Validate timezone
            pytz.timezone(timezone_name)
            self.timezones[city] = timezone_name
            return True
        except pytz.exceptions.UnknownTimeZoneError:
            return False

    def remove_timezone(self, city: str) -> bool:
        """
        Remove a timezone from the clock

        Args:
            city: City name to remove

        Returns:
            True if removed, False if not found
        """
        if city in self.timezones:
            del self.timezones[city]
            return True
        return False

    def list_available_timezones(self) -> List[str]:
        """
        Get list of all available timezones

        Returns:
            List of timezone names
        """
        return pytz.all_timezones

    def toggle_format(self):
        """Toggle between 24-hour and 12-hour format"""
        self.use_24h_format = not self.use_24h_format
        status = "24-hour" if self.use_24h_format else "12-hour"
        print(f"✓ Switched to {status} format")

    def run_interactive(self):
        """Run the clock in interactive mode"""
        print("\n🕐 Digital Clock - World Timezones")
        print("Commands: display (d), toggle (t), add (a), remove (r), list (l), quit (q)\n")

        while True:
            try:
                command = input("Enter command: ").strip().lower()

                if command in ['d', 'display']:
                    self.display_clocks()
                    self.display_local_time()

                elif command in ['t', 'toggle']:
                    self.toggle_format()

                elif command in ['a', 'add']:
                    city = input("Enter city name: ").strip()
                    tz = input("Enter timezone (e.g., Asia/Tokyo): ").strip()
                    if self.add_timezone(city, tz):
                        print(f"✓ Added {city}")
                    else:
                        print(f"✗ Invalid timezone: {tz}")

                elif command in ['r', 'remove']:
                    city = input("Enter city name to remove: ").strip()
                    if self.remove_timezone(city):
                        print(f"✓ Removed {city}")
                    else:
                        print(f"✗ City not found: {city}")

                elif command in ['l', 'list']:
                    zones = self.list_available_timezones()
                    print(f"\nTotal available timezones: {len(zones)}")
                    print("Sample timezones:")
                    for tz in zones[:20]:
                        print(f"  - {tz}")
                    print("  ... and more\n")

                elif command in ['q', 'quit', 'exit']:
                    print("Goodbye!")
                    break

                else:
                    print("Unknown command. Try: display, toggle, add, remove, list, or quit")

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"Error: {e}")

    def run_continuous(self, update_interval: int = 1):
        """
        Run the clock continuously, updating at regular intervals

        Args:
            update_interval: Update interval in seconds
        """
        try:
            while True:
                self.display_clocks()
                self.display_local_time()
                print(f"(Updating every {update_interval} second(s). Press Ctrl+C to stop)\n")
                import time
                time.sleep(update_interval)
        except KeyboardInterrupt:
            print("\n\nClock stopped. Goodbye!")


def main():
    """Main entry point"""
    clock = WorldClock()

    # Check command line arguments
    if len(sys.argv) > 1:
        if sys.argv[1] == '--continuous' or sys.argv[1] == '-c':
            interval = int(sys.argv[2]) if len(sys.argv) > 2 else 1
            clock.run_continuous(interval)
        elif sys.argv[1] == '--interactive' or sys.argv[1] == '-i':
            clock.run_interactive()
        elif sys.argv[1] == '--help' or sys.argv[1] == '-h':
            print("""
Digital Clock - World Timezones

Usage:
  python clock.py                 Display clocks once
  python clock.py -c [interval]   Run continuously (default interval: 1 second)
  python clock.py -i              Run in interactive mode
  python clock.py -h              Show this help message

Examples:
  python clock.py -c              Update every 1 second
  python clock.py -c 2            Update every 2 seconds
  python clock.py -i              Interactive mode with commands
            """)
        else:
            print(f"Unknown option: {sys.argv[1]}")
            print("Use -h or --help for usage information")
    else:
        # Default: display once and show local time
        clock.display_clocks()
        clock.display_local_time()


if __name__ == '__main__':
    main()