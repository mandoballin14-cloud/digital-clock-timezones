# Digital Clock - World Timezones

A beautiful, responsive digital clock application that displays the current time in multiple timezones around the world. Available in both web and Python versions.

## Features

✨ **Key Features:**
- 🌍 Display time in 12+ major world timezones
- 🎨 Beautiful, responsive UI with glassmorphism design
- ⏰ Real-time clock updates every second
- 🔄 Toggle between 24-hour and 12-hour formats
- ➕ Add custom timezones dynamically
- 📱 Fully responsive for desktop, tablet, and mobile
- 🌙 Dark theme with gradient background
- 🚀 Fast and lightweight

## Web Version

### Installation

Simply download the files or clone this repository:

```bash
git clone https://github.com/mandoballin14-cloud/digital-clock-timezones.git
cd digital-clock-timezones
```

### Usage

1. Open `index.html` in your web browser
2. The clock will automatically start displaying times for all configured timezones
3. Use the control buttons to:
   - **Toggle 24H/12H**: Switch between 24-hour and 12-hour time format
   - **Add Custom Timezone**: Add additional timezones by entering the timezone name

### Supported Timezones (Web)

Pre-configured timezones:
- New York (EST/EDT)
- London (GMT/BST)
- Paris (CET/CEST)
- Dubai (GST)
- Tokyo (JST)
- Sydney (AEDT/AEST)
- Los Angeles (PST/PDT)
- Singapore (SGT)
- India (IST)
- São Paulo (BRT)
- Moscow (MSK)
- Bangkok (ICT)

### Adding Custom Timezones (Web)

Click "Add Custom Timezone" and enter:
- **Timezone Name**: Standard timezone format (e.g., `Asia/Hong_Kong`, `Australia/Melbourne`)
- **Display Name**: How you want to see it (e.g., `Hong Kong`, `Melbourne`)

### File Structure (Web)

```
digital-clock-timezones/
├── index.html          # Main HTML file
├── styles.css          # Styling and layout
├── script.js           # Clock logic and interactions
├── clock.py            # Python implementation
└── README.md           # This file
```

## Python Version

### Requirements

```bash
pip install pytz
```

### Installation

```bash
# Clone the repository
git clone https://github.com/mandoballin14-cloud/digital-clock-timezones.git
cd digital-clock-timezones

# Install dependencies
pip install -r requirements.txt
```

### Usage

#### Display Once
```bash
python clock.py
```

#### Continuous Mode
Updates clock every second (or specified interval):
```bash
python clock.py -c              # Update every 1 second
python clock.py -c 2            # Update every 2 seconds
python clock.py --continuous    # Long form
```

#### Interactive Mode
```bash
python clock.py -i
# Commands available:
#   display (d)  - Show all timezones
#   toggle (t)   - Toggle 24-hour/12-hour format
#   add (a)      - Add custom timezone
#   remove (r)   - Remove timezone
#   list (l)     - List available timezones
#   quit (q)     - Exit
```

#### Help
```bash
python clock.py -h
python clock.py --help
```

### Available Timezones (Python)

The Python version supports all IANA timezone names. Some examples:
- `America/New_York`
- `Europe/London`
- `Asia/Tokyo`
- `Australia/Sydney`
- `America/Los_Angeles`
- `Asia/Kolkata`
- `Europe/Paris`
- `Asia/Dubai`
- And all 400+ IANA timezones

### Example Python Usage

```python
from clock import WorldClock

# Create clock instance
clock = WorldClock()

# Display all timezones
clock.display_clocks()

# Add custom timezone
clock.add_timezone('Hong Kong', 'Asia/Hong_Kong')

# Toggle format
clock.toggle_format()

# Remove timezone
clock.remove_timezone('Los Angeles')

# Get time in specific timezone
time = clock.get_time_in_timezone('Asia/Tokyo')
print(clock.format_time(time))
```

## Browser Compatibility

- Chrome/Edge: ✅ Full support
- Firefox: ✅ Full support
- Safari: ✅ Full support
- IE 11: ⚠️ Limited support

## Timezone Database

Both versions use:
- **Web**: Browser's native Intl API with IANA timezone database
- **Python**: PyTZ library with full IANA timezone support

## Technical Details

### Web Version
- **HTML5**: Semantic markup
- **CSS3**: Flexbox, Grid, Animations, Backdrop filters
- **JavaScript (ES6+)**: Intl API for timezone support
- **No dependencies**: Fully self-contained

### Python Version
- **Python 3.6+**: Required
- **PyTZ**: For timezone handling
- **Standard Library**: datetime, os, sys

## Features in Detail

### 24-Hour / 12-Hour Toggle
Instantly switch between military time (24-hour) and standard time (12-hour with AM/PM).

### Add Custom Timezones
Dynamically add any timezone supported by the IANA timezone database.

### Responsive Design
- Desktop: 4-column grid
- Tablet: 2-3 column grid
- Mobile: Single column stack

### Real-time Updates
Clock updates every second automatically.

### Local Time Display
Your system's local time is always visible at the bottom.

## Performance

- Web version: **~50KB total** (uncompressed)
- Python version: Minimal memory footprint
- No external APIs required (offline capable)
- Smooth 60fps animations

## Customization

### Web Version - Colors
Edit `styles.css`:
```css
body {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.time {
    color: #4ff3ff;
}
```

### Web Version - Add/Remove Timezones
Edit `timezones` object in `script.js`:
```javascript
const timezones = {
    'ny-time': { name: 'America/New_York', display: 'New York' },
    // Add or remove entries here
};
```

### Python Version - Default Timezones
Edit the `__init__` method in `clock.py`:
```python
self.timezones = {
    'New York': 'America/New_York',
    # Add or remove here
}
```

## License

MIT License - Feel free to use this in your projects!

## Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest new features
- Improve documentation
- Submit pull requests

## Troubleshooting

### Web Version
- **Clocks show "--:--:--"**: Check browser console for errors, ensure JavaScript is enabled
- **Custom timezone not working**: Verify timezone name format (e.g., `Asia/Tokyo` not `Asia/tokyo`)

### Python Version
- **ModuleNotFoundError: No module named 'pytz'**: Install with `pip install pytz`
- **Invalid timezone error**: Use `python clock.py -l` to see all valid timezone names

## Future Enhancements

- [ ] Local storage for custom timezones
- [ ] Alarm/reminder functionality
- [ ] Timezone search/autocomplete
- [ ] Dark/Light theme toggle
- [ ] Weather display per timezone
- [ ] Analog clock faces
- [ ] Multiple language support
- [ ] Progressive Web App (PWA)

## Support

For issues or questions:
1. Check the troubleshooting section
2. Open an issue on GitHub
3. Review timezone database documentation

---

**Made with ❤️ for time zone lovers everywhere**