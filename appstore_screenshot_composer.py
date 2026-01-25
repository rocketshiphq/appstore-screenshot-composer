#!/usr/bin/env python3
"""
App Store Screenshot Composer

Generate professional App Store marketing screenshots with:
- Text overlays with elegant serif typography
- Phone/tablet frames with rounded corners
- Configurable color palettes and backgrounds
- Support for iPhone and iPad sizes

Requirements:
    pip install Pillow

Usage:
    1. Copy screenshot_config.example.py to screenshot_config.py
    2. Customize the configuration for your app
    3. Add your source screenshots to the input directory
    4. Run: python3 appstore_screenshot_composer.py

Author: https://github.com/anthropics/claude-code
License: MIT
"""

from PIL import Image, ImageDraw, ImageFont
import os
import sys

# Import configuration
try:
    import screenshot_config as config
except ImportError:
    print("Error: screenshot_config.py not found.")
    print()
    print("To get started:")
    print("  1. Copy screenshot_config.example.py to screenshot_config.py")
    print("  2. Customize the configuration for your app")
    print("  3. Run this script again")
    sys.exit(1)


def get_font(size, bold=False):
    """Get font at specified size, preferring elegant serifs from config."""
    font_paths = config.FONT_PATHS_BOLD if bold else config.FONT_PATHS_REGULAR

    # Try bold paths first if bold requested, then fall back to regular
    if bold:
        font_paths = config.FONT_PATHS_BOLD + config.FONT_PATHS_REGULAR

    for path in font_paths:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                continue

    # Fallback to default
    print("  Warning: No configured fonts found, using default")
    return ImageFont.load_default()


def create_rounded_rectangle_mask(size, radius):
    """Create a mask for rounded corners."""
    mask = Image.new('L', size, 0)
    draw = ImageDraw.Draw(mask)
    draw.rounded_rectangle([(0, 0), size], radius=radius, fill=255)
    return mask


def add_phone_frame(screenshot, corner_radius=80):
    """Add rounded corners to simulate phone screen."""
    mask = create_rounded_rectangle_mask(screenshot.size, corner_radius)
    output = Image.new('RGBA', screenshot.size, (0, 0, 0, 0))
    output.paste(screenshot, mask=mask)
    return output


def add_device_border(screenshot, border_width=8, corner_radius=60, border_color=(255, 255, 255, 255)):
    """Add a border around the device screenshot."""
    border_img = Image.new('RGBA',
        (screenshot.width + border_width * 2, screenshot.height + border_width * 2),
        (0, 0, 0, 0))

    draw = ImageDraw.Draw(border_img)
    draw.rounded_rectangle(
        [(0, 0), (border_img.width - 1, border_img.height - 1)],
        radius=corner_radius + border_width,
        fill=border_color
    )

    border_img.paste(screenshot, (border_width, border_width), screenshot)
    return border_img


def get_background_color(bg_key):
    """Get RGB color tuple from config color key."""
    default_color = (240, 240, 240)  # Light gray fallback
    return config.COLORS.get(bg_key, default_color)


def get_text_color(bg_key):
    """Get appropriate text color based on background."""
    dark_backgrounds = getattr(config, 'DARK_BACKGROUNDS', ['dark', 'mocha', 'black'])
    if bg_key in dark_backgrounds:
        return config.COLORS.get("light_text", (255, 255, 255))
    return config.COLORS.get("dark_text", (30, 30, 30))


def get_layout_value(key, is_ipad=False):
    """Get layout value from config, with device-specific prefix."""
    layout = config.LAYOUT
    if is_ipad:
        ipad_key = f"ipad_{key}"
        if ipad_key in layout:
            return layout[ipad_key]
    else:
        iphone_key = f"iphone_{key}"
        if iphone_key in layout:
            return layout[iphone_key]
    return layout.get(key, 0)


def generate_screenshot(screenshot_config, input_dir, output_dir, canvas_width, canvas_height, device_prefix=""):
    """Generate a single App Store screenshot."""
    is_ipad = device_prefix == "ipad_"

    # Get colors
    bg_key = screenshot_config.get("bg", "light")
    bg_color = get_background_color(bg_key)
    text_color = get_text_color(bg_key)

    # Create solid background
    canvas = Image.new('RGB', (canvas_width, canvas_height), bg_color)
    draw = ImageDraw.Draw(canvas, 'RGBA')

    # Load the source screenshot
    screenshot_path = os.path.join(input_dir, screenshot_config["image"])
    if not os.path.exists(screenshot_path):
        print(f"  Skipped: {screenshot_config['image']} (file not found)")
        return False

    screenshot = Image.open(screenshot_path)

    # Calculate device size
    size_ratio = get_layout_value("size_ratio", is_ipad)
    device_width = int(canvas_width * size_ratio)
    device_height = int(device_width * (screenshot.height / screenshot.width))

    # Ensure device doesn't exceed available space
    text_reserve = get_layout_value("text_reserve", is_ipad)
    max_device_height = int(canvas_height - text_reserve)
    if device_height > max_device_height:
        device_height = max_device_height
        device_width = int(device_height * (screenshot.width / screenshot.height))

    # Resize screenshot
    screenshot = screenshot.resize((device_width, device_height), Image.Resampling.LANCZOS)

    # Add rounded corners
    screenshot_rgba = screenshot.convert('RGBA')
    corner_radius = get_layout_value("corner_radius", is_ipad)
    screenshot_with_frame = add_phone_frame(screenshot_rgba, corner_radius=corner_radius)

    # Add border for iPhone (iPad typically shows content without phone frame)
    show_device_border = getattr(config, 'SHOW_DEVICE_BORDER', {'iphone': True, 'ipad': False})
    if (is_ipad and show_device_border.get('ipad', False)) or (not is_ipad and show_device_border.get('iphone', True)):
        border_width = config.LAYOUT.get("device_border_width", 8)
        screenshot_with_border = add_device_border(
            screenshot_with_frame,
            border_width=border_width,
            corner_radius=corner_radius
        )
    else:
        screenshot_with_border = screenshot_with_frame

    final_device_width = screenshot_with_border.width
    final_device_height = screenshot_with_border.height

    # Calculate font size based on line count
    headline = screenshot_config["headline"]
    num_lines = len(headline.split('\n'))

    if num_lines >= 3:
        base_font_size = get_layout_value("font_size_3_lines", is_ipad)
    else:
        base_font_size = get_layout_value("font_size_2_lines", is_ipad)

    # Auto-scale font if text is too wide
    max_text_width = canvas_width - 100  # 50px padding each side
    min_font_size = config.LAYOUT.get("min_font_size", 60)
    headline_lines = headline.split('\n')

    while base_font_size > min_font_size:
        headline_font = get_font(base_font_size, bold=True)
        too_wide = False
        for line in headline_lines:
            bbox = draw.textbbox((0, 0), line, font=headline_font)
            line_width = bbox[2] - bbox[0]
            if line_width > max_text_width:
                too_wide = True
                break
        if not too_wide:
            break
        base_font_size -= 5

    headline_font = get_font(base_font_size, bold=True)

    # Calculate text layout
    line_heights = []
    line_widths = []
    for line in headline_lines:
        bbox = draw.textbbox((0, 0), line, font=headline_font)
        line_widths.append(bbox[2] - bbox[0])
        line_heights.append(bbox[3] - bbox[1])

    line_spacing = get_layout_value("line_spacing", is_ipad)
    total_headline_height = sum(line_heights) + (len(headline_lines) - 1) * line_spacing

    # Position text at top
    text_top_padding = get_layout_value("text_top_padding", is_ipad)
    text_y = text_top_padding

    # Draw headline (centered)
    current_y = text_y
    for i, line in enumerate(headline_lines):
        line_x = (canvas_width - line_widths[i]) // 2
        draw.text((line_x, current_y), line, font=headline_font, fill=text_color)
        current_y += line_heights[i] + line_spacing

    # Position device below text with overflow
    text_gap = get_layout_value("text_gap", is_ipad)
    text_bottom = text_y + total_headline_height + text_gap
    device_x = (canvas_width - final_device_width) // 2
    device_y = text_bottom

    # Allow device to extend past bottom (creates visual interest)
    overflow = get_layout_value("overflow", is_ipad)
    max_device_y = canvas_height - final_device_height + overflow
    if device_y > max_device_y:
        device_y = max_device_y

    # Paste device screenshot
    canvas_rgba = canvas.convert('RGBA')
    canvas_rgba.paste(screenshot_with_border, (device_x, device_y), screenshot_with_border)

    # Convert back to RGB and save
    canvas = canvas_rgba.convert('RGB')
    output_filename = device_prefix + screenshot_config["output"]
    output_path = os.path.join(output_dir, output_filename)
    canvas.save(output_path, "PNG", quality=95)
    print(f"  Created: {output_filename}")

    return True


def main():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    input_dir = os.path.join(script_dir, config.INPUT_DIR_NAME)
    output_dir = os.path.join(script_dir, config.OUTPUT_DIR_NAME)

    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    app_name = getattr(config, 'APP_NAME', 'App')
    app_desc = getattr(config, 'APP_DESCRIPTION', '')

    print("=" * 60)
    print("App Store Screenshot Composer")
    if app_desc:
        print(f"App: {app_name} - {app_desc}")
    else:
        print(f"App: {app_name}")
    print("=" * 60)
    print(f"iPhone: {config.IPHONE_WIDTH}x{config.IPHONE_HEIGHT}")
    print(f"iPad:   {config.IPAD_WIDTH}x{config.IPAD_HEIGHT}")
    print(f"Input:  {input_dir}")
    print(f"Output: {output_dir}")
    print()

    # Check input files
    print("Input files:")
    missing_count = 0
    for sc in config.SCREENSHOTS:
        expected_path = os.path.join(input_dir, sc["image"])
        exists = os.path.exists(expected_path)
        status = "OK" if exists else "MISSING"
        print(f"  [{status}] {sc['image']}")
        if not exists:
            missing_count += 1
    print()

    if missing_count == len(config.SCREENSHOTS):
        print("No input files found.")
        print(f"Add your app screenshots to: {input_dir}")
        return

    # Generate iPhone screenshots
    print("Generating iPhone screenshots...")
    iphone_count = 0
    for sc in config.SCREENSHOTS:
        if generate_screenshot(sc, input_dir, output_dir, config.IPHONE_WIDTH, config.IPHONE_HEIGHT, ""):
            iphone_count += 1

    # Generate iPad screenshots
    print()
    print("Generating iPad screenshots...")
    ipad_count = 0
    for sc in config.SCREENSHOTS:
        if generate_screenshot(sc, input_dir, output_dir, config.IPAD_WIDTH, config.IPAD_HEIGHT, "ipad_"):
            ipad_count += 1

    print()
    print("=" * 60)
    print(f"Done! Generated {iphone_count} iPhone + {ipad_count} iPad screenshots")
    print(f"Output: {output_dir}")
    print("=" * 60)


if __name__ == "__main__":
    main()
