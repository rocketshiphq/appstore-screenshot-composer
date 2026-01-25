"""
Screenshot Configuration Example

Copy this file to screenshot_config.py and customize for your app.
"""

# =============================================================================
# APP IDENTITY
# =============================================================================
APP_NAME = "Your App Name"
APP_DESCRIPTION = "Your app tagline"

# =============================================================================
# DEVICE DIMENSIONS (App Store requirements)
# =============================================================================
# iPhone 6.7" (iPhone 14 Plus, 15 Plus, 16 Plus)
IPHONE_WIDTH = 1284
IPHONE_HEIGHT = 2778

# iPad 13" (iPad Pro)
IPAD_WIDTH = 2048
IPAD_HEIGHT = 2732

# =============================================================================
# COLOR PALETTE
# =============================================================================
# Define your brand colors here. Use descriptive keys.
COLORS = {
    # Light backgrounds
    "light": (245, 245, 245),       # Near-white
    "cream": (216, 204, 196),       # Warm cream

    # Dark backgrounds
    "dark": (30, 30, 30),           # Near-black
    "mocha": (100, 85, 75),         # Warm brown

    # Text colors (used automatically based on background)
    "dark_text": (30, 30, 30),      # For light backgrounds
    "light_text": (255, 255, 255),  # For dark backgrounds
}

# List which background keys are "dark" (will use light_text)
DARK_BACKGROUNDS = ["dark", "mocha"]

# =============================================================================
# TYPOGRAPHY
# =============================================================================
# Fonts to try in order of preference (first available is used)
# Paths are for macOS - adjust for other platforms

FONT_PATHS_REGULAR = [
    # Elegant serifs (recommended)
    "/Library/Fonts/Cormorant-Regular.ttf",
    "/Library/Fonts/PlayfairDisplay-Regular.ttf",
    "/System/Library/Fonts/Supplemental/Didot.ttc",
    "/System/Library/Fonts/NewYork.ttf",
    # Fallbacks
    "/System/Library/Fonts/Supplemental/Georgia.ttf",
    "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
]

FONT_PATHS_BOLD = [
    "/Library/Fonts/Cormorant-SemiBold.ttf",
    "/Library/Fonts/PlayfairDisplay-Bold.ttf",
    "/System/Library/Fonts/Supplemental/Didot.ttc",
    "/System/Library/Fonts/NewYork.ttf",
]

# =============================================================================
# DIRECTORIES
# =============================================================================
INPUT_DIR_NAME = "screenshots_input"    # Your source screenshots
OUTPUT_DIR_NAME = "screenshots_output"  # Generated App Store images

# =============================================================================
# DEVICE BORDER SETTINGS
# =============================================================================
# Whether to show a white border around the device frame
SHOW_DEVICE_BORDER = {
    "iphone": True,   # iPhone typically shown with device frame
    "ipad": False,    # iPad often shown without frame (content focus)
}

# =============================================================================
# SCREENSHOT CONFIGURATIONS
# =============================================================================
# Define each screenshot with:
#   - image: source filename in INPUT_DIR_NAME
#   - headline: marketing text (\n for line breaks)
#   - bg: background color key from COLORS
#   - output: output filename

SCREENSHOTS = [
    {
        "image": "screen_1.png",
        "headline": "Your compelling\nheadline here.",
        "bg": "light",
        "output": "screenshot_1.png"
    },
    {
        "image": "screen_2.png",
        "headline": "Another great\nfeature highlight.",
        "bg": "dark",
        "output": "screenshot_2.png"
    },
    {
        "image": "screen_3.png",
        "headline": "Keep it short.\nTwo to three lines max.",
        "bg": "light",
        "output": "screenshot_3.png"
    },
    # Add more screenshots as needed (App Store allows up to 10)
]

# =============================================================================
# LAYOUT SETTINGS
# =============================================================================
LAYOUT = {
    # Device size as percentage of canvas width
    "iphone_size_ratio": 0.75,
    "ipad_size_ratio": 0.55,

    # Rounded corner radius
    "iphone_corner_radius": 65,
    "ipad_corner_radius": 90,

    # Border width (if SHOW_DEVICE_BORDER is True)
    "device_border_width": 8,

    # Text positioning
    "iphone_text_top_padding": 120,
    "ipad_text_top_padding": 180,
    "iphone_line_spacing": 12,
    "ipad_line_spacing": 20,
    "iphone_text_gap": 50,      # Gap between text and device
    "ipad_text_gap": 80,

    # Font sizes (auto-scales down if text too wide)
    "iphone_font_size_2_lines": 145,
    "iphone_font_size_3_lines": 110,
    "ipad_font_size_2_lines": 200,
    "ipad_font_size_3_lines": 150,
    "min_font_size": 60,

    # How much device extends past bottom edge (creates visual interest)
    "iphone_overflow": 350,
    "ipad_overflow": 450,

    # Space reserved for text at top
    "iphone_text_reserve": 450,
    "ipad_text_reserve": 700,
}
