// Timezone configuration
const timezones = {
    'ny-time': { name: 'America/New_York', display: 'New York' },
    'london-time': { name: 'Europe/London', display: 'London' },
    'paris-time': { name: 'Europe/Paris', display: 'Paris' },
    'dubai-time': { name: 'Asia/Dubai', display: 'Dubai' },
    'tokyo-time': { name: 'Asia/Tokyo', display: 'Tokyo' },
    'sydney-time': { name: 'Australia/Sydney', display: 'Sydney' },
    'la-time': { name: 'America/Los_Angeles', display: 'Los Angeles' },
    'singapore-time': { name: 'Asia/Singapore', display: 'Singapore' },
    'india-time': { name: 'Asia/Kolkata', display: 'India' },
    'saopaulo-time': { name: 'America/Sao_Paulo', display: 'São Paulo' },
    'moscow-time': { name: 'Europe/Moscow', display: 'Moscow' },
    'bangkok-time': { name: 'Asia/Bangkok', display: 'Bangkok' }
};

let use24HourFormat = true;

// Format time helper function
function formatTime(date, use24H = true) {
    const hours = String(date.getHours()).padStart(2, '0');
    const minutes = String(date.getMinutes()).padStart(2, '0');
    const seconds = String(date.getSeconds()).padStart(2, '0');

    if (use24H) {
        return `${hours}:${minutes}:${seconds}`;
    } else {
        let displayHours = date.getHours() % 12;
        if (displayHours === 0) displayHours = 12;
        displayHours = String(displayHours).padStart(2, '0');
        const ampm = date.getHours() >= 12 ? 'PM' : 'AM';
        return `${displayHours}:${minutes}:${seconds} ${ampm}`;
    }
}

// Update all clocks
function updateClocks() {
    const now = new Date();

    // Update each timezone
    for (const [elementId, tzConfig] of Object.entries(timezones)) {
        const element = document.getElementById(elementId);
        if (element) {
            const formatter = new Intl.DateTimeFormat('en-US', {
                timeZone: tzConfig.name,
                year: 'numeric',
                month: '2-digit',
                day: '2-digit',
                hour: '2-digit',
                minute: '2-digit',
                second: '2-digit',
                hour12: !use24HourFormat
            });

            const parts = formatter.formatToParts(now);
            let timeString = '';

            if (use24HourFormat) {
                const hour = parts.find(p => p.type === 'hour')?.value || '00';
                const minute = parts.find(p => p.type === 'minute')?.value || '00';
                const second = parts.find(p => p.type === 'second')?.value || '00';
                timeString = `${hour}:${minute}:${second}`;
            } else {
                const hour = parts.find(p => p.type === 'hour')?.value || '00';
                const minute = parts.find(p => p.type === 'minute')?.value || '00';
                const second = parts.find(p => p.type === 'second')?.value || '00';
                const dayperiod = parts.find(p => p.type === 'dayPeriod')?.value || 'AM';
                timeString = `${hour}:${minute}:${second} ${dayperiod}`;
            }

            element.textContent = timeString;
        }
    }

    // Update local time
    const localElement = document.getElementById('local-time');
    if (localElement) {
        localElement.textContent = formatTime(now, use24HourFormat);
    }
}

// Toggle 24H/12H format
document.getElementById('toggle-format').addEventListener('click', function() {
    use24HourFormat = !use24HourFormat;
    this.textContent = use24HourFormat ? 'Toggle 24H/12H' : 'Toggle 24H/12H';
    updateClocks();
});

// Add custom timezone
document.getElementById('add-timezone').addEventListener('click', function() {
    const timezoneName = prompt('Enter timezone name (e.g., Asia/Hong_Kong):');
    const displayName = prompt('Enter display name (e.g., Hong Kong):');

    if (timezoneName && displayName) {
        try {
            // Test if timezone is valid
            new Intl.DateTimeFormat('en-US', { timeZone: timezoneName });

            // Create new clock card
            const clockGrid = document.querySelector('.clock-grid');
            const newCard = document.createElement('div');
            newCard.className = 'clock-card';
            newCard.innerHTML = `
                <div class="timezone-name">${displayName}</div>
                <div class="timezone-abbr">${timezoneName}</div>
                <div class="time" id="custom-${Date.now()}">--:--:--</div>
                <button class="remove-btn" style="font-size: 0.8em; padding: 5px 10px; margin-top: 10px;">Remove</button>
            `;

            const timeId = `custom-${Date.now()}`;
            timezones[timeId] = { name: timezoneName, display: displayName };

            clockGrid.appendChild(newCard);

            // Add remove functionality
            newCard.querySelector('.remove-btn').addEventListener('click', function() {
                delete timezones[timeId];
                newCard.remove();
            });

            updateClocks();
            alert(`Added ${displayName} timezone!`);
        } catch (e) {
            alert('Invalid timezone name. Please use format like: Asia/Tokyo, America/New_York');
        }
    }
});

// Update clocks every second
setInterval(updateClocks, 1000);

// Initial update
updateClocks();