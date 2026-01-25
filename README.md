# App Store Screenshot Composer

Generate professional App Store marketing screenshots with text overlays, device frames, and customizable styling.

## Features

- Text overlays with elegant serif typography
- Automatic font scaling for long headlines
- Device frames with rounded corners and optional borders
- Configurable color palettes
- Support for both iPhone and iPad sizes
- Batch generation from a single command

## Example Output

```
┌─────────────────────────┐
│                         │
│   Your compelling       │
│   headline here.        │
│                         │
│      ┌─────────┐        │
│      │         │        │
│      │  App    │        │
│      │  Screen │        │
│      │         │        │
│      │         │        │
│      └─────────┘        │
└─────────────────────────┘
```

## Requirements

- Python 3.7+
- Pillow (PIL)

```bash
pip install Pillow
```

## Quick Start

1. **Clone this repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/appstore-screenshot-composer.git
   cd appstore-screenshot-composer
   ```

2. **Create your configuration**
   ```bash
   cp screenshot_config.example.py screenshot_config.py
   ```

3. **Edit `screenshot_config.py`** with your app's:
   - Name and description
   - Color palette
   - Headlines for each screenshot
   - Input/output filenames

4. **Add your source screenshots**

   Place your app screenshots in the input directory (default: `screenshots_input/`)

5. **Generate screenshots**
   ```bash
   python3 appstore_screenshot_composer.py
   ```

6. **Find your output** in the output directory (default: `screenshots_output/`)

## Configuration Reference

### Colors

Define your brand colors in the `COLORS` dictionary:

```python
COLORS = {
    "light": (245, 245, 245),    # RGB tuple
    "dark": (30, 30, 30),
    "brand": (66, 133, 244),     # Your brand color
    "dark_text": (30, 30, 30),   # For light backgrounds
    "light_text": (255, 255, 255), # For dark backgrounds
}

# Specify which backgrounds should use light text
DARK_BACKGROUNDS = ["dark", "brand"]
```

### Screenshots

Define each screenshot in the `SCREENSHOTS` list:

```python
SCREENSHOTS = [
    {
        "image": "home_screen.png",      # Source file in input dir
        "headline": "Track your\nprogress daily.",  # \n for line breaks
        "bg": "light",                   # Color key from COLORS
        "output": "screenshot_1.png"     # Output filename
    },
    # ... more screenshots
]
```

### Layout

Adjust spacing, sizes, and positioning in the `LAYOUT` dictionary:

```python
LAYOUT = {
    "iphone_size_ratio": 0.75,     # Device width as % of canvas
    "iphone_corner_radius": 65,    # Rounded corners
    "iphone_font_size_2_lines": 145,  # Font size for 2-line headlines
    "iphone_overflow": 350,        # How much device extends past bottom
    # ... see example config for all options
}
```

### Fonts

The composer looks for elegant serif fonts in order of preference. Customize for your system:

```python
FONT_PATHS_BOLD = [
    "/Library/Fonts/YourFont-Bold.ttf",
    # Fallbacks...
]
```

## App Store Screenshot Sizes

The default configuration generates:

| Device | Dimensions | Use For |
|--------|------------|---------|
| iPhone | 1284 x 2778 | 6.7" display (required) |
| iPad | 2048 x 2732 | 13" display (required for iPad apps) |

Modify `IPHONE_WIDTH`, `IPHONE_HEIGHT`, etc. in your config if needed.

## Tips

1. **Headlines**: Keep them short (2-3 lines max). The script auto-scales fonts but shorter is punchier.

2. **Alternating backgrounds**: Mix light and dark backgrounds for visual variety in the App Store listing.

3. **Device overflow**: The script intentionally lets the device extend past the bottom edge - this creates visual interest and is common in premium app marketing.

4. **Source screenshots**: Capture at the highest resolution possible. The script will resize them.

## License

MIT License - Use freely in your projects.
