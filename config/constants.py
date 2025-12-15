#constants.py
# Message limits
MAX_CONTEXT_MESSAGES = 500    # Messages kept in memory
MAX_AGENT_MESSAGES = 50       # Messages sent to Claude

# Burst detection
BURST_TIME_WINDOW = 15        # Seconds to consider messages a "burst"
BURST_MIN_MESSAGES = 2        # Min messages for burst handling
BURST_WAIT_TIME = 6           # Wait before processing burst

# Response timing
RESPONSE_COOLDOWN = 10        # Seconds between responses
GLOBAL_RESPONSE_LOCK_TIMEOUT = 5

# Telegram supported reactions (subset)
SUPPORTED_REACTIONS = {'👍', '👎', '❤️', '🔥', '😁', '🤔', '😱', '🤬', ...}

# Mood hints (persona-specific, with weights)
MOOD_HINTS = [
    ("wants to argue", 3),
    ("feeling sarcastic", 2),
    ("bored, looking for attention", 2),
    ("nihilistic mood", 1),
    ...
]