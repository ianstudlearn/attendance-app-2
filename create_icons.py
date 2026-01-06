"""
Icon Generator for Attendance App
Converts SVG to PNG icons for PWA
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    from PIL import ImageColor
except ImportError:
    print("Installing required package: Pillow")
    import subprocess
    import sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])
    from PIL import Image, ImageDraw, ImageFont
    from PIL import ImageColor

def create_icon(size, filename):
    """Create a gradient icon with clipboard and checkmarks"""
    
    # Create image with gradient background
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Draw gradient background (rounded rectangle)
    corner_radius = int(size * 0.234)  # 120/512 ratio
    
    # Simple gradient approximation
    for y in range(size):
        # Color interpolation from #4CAF50 to #45a049
        ratio = y / size
        r = int(76 + (69 - 76) * ratio)
        g = int(175 + (160 - 175) * ratio)
        b = int(80 + (73 - 80) * ratio)
        color = (r, g, b, 255)
        draw.rectangle([0, y, size, y+1], fill=color)
    
    # Create rounded corners mask
    mask = Image.new('L', (size, size), 0)
    mask_draw = ImageDraw.Draw(mask)
    mask_draw.rounded_rectangle([0, 0, size, size], corner_radius, fill=255)
    
    # Apply mask
    result = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    result.paste(img, (0, 0), mask)
    draw = ImageDraw.Draw(result)
    
    # Scale factors
    s = size / 512
    
    # Draw clipboard background (white rounded rectangle)
    clipboard_x = int(128 * s)
    clipboard_y = int(96 * s)
    clipboard_w = int(256 * s)
    clipboard_h = int(320 * s)
    clipboard_r = int(24 * s)
    
    draw.rounded_rectangle(
        [clipboard_x, clipboard_y, clipboard_x + clipboard_w, clipboard_y + clipboard_h],
        clipboard_r,
        fill=(255, 255, 255, 242)
    )
    
    # Draw clipboard clip (dark green rounded rectangle)
    clip_x = int(206 * s)
    clip_y = int(72 * s)
    clip_w = int(100 * s)
    clip_h = int(48 * s)
    clip_r = int(12 * s)
    
    draw.rounded_rectangle(
        [clip_x, clip_y, clip_x + clip_w, clip_y + clip_h],
        clip_r,
        fill=(46, 125, 50, 255)
    )
    
    # Draw clip inner rectangle (semi-transparent white)
    inner_x = int(218 * s)
    inner_y = int(84 * s)
    inner_w = int(76 * s)
    inner_h = int(24 * s)
    inner_r = int(8 * s)
    
    draw.rounded_rectangle(
        [inner_x, inner_y, inner_x + inner_w, inner_y + inner_h],
        inner_r,
        fill=(255, 255, 255, 76)
    )
    
    # Draw checkmark items (lines and circles)
    line_width = max(2, int(16 * s))
    positions = [180, 240, 300]
    
    for pos in positions:
        y = int(pos * s)
        x1 = int(168 * s)
        x2 = int(208 * s)
        cx = int(228 * s)
        circle_r = int(8 * s)
        
        # Draw line
        draw.line([x1, y, x2, y], fill=(76, 175, 80, 255), width=line_width)
        
        # Draw circle (filled)
        draw.ellipse(
            [cx - circle_r, y - circle_r, cx + circle_r, y + circle_r],
            fill=(76, 175, 80, 255)
        )
    
    # Draw clock icon
    clock_cx = int(328 * s)
    clock_cy = int(360 * s)
    clock_r = int(48 * s)
    clock_inner_r = int(36 * s)
    
    # Outer circle (dark green)
    draw.ellipse(
        [clock_cx - clock_r, clock_cy - clock_r, clock_cx + clock_r, clock_cy + clock_r],
        fill=(46, 125, 50, 255)
    )
    
    # Inner circle (white)
    draw.ellipse(
        [clock_cx - clock_inner_r, clock_cy - clock_inner_r, 
         clock_cx + clock_inner_r, clock_cy + clock_inner_r],
        fill=(255, 255, 255, 255)
    )
    
    # Clock hands
    hand_width = max(2, int(4 * s))
    
    # Hour hand (vertical, pointing up)
    hand_y = clock_cy - int(24 * s)
    draw.line([clock_cx, clock_cy, clock_cx, hand_y], 
              fill=(46, 125, 50, 255), width=hand_width)
    
    # Minute hand (horizontal, pointing right)
    hand_x = clock_cx + int(16 * s)
    draw.line([clock_cx, clock_cy, hand_x, clock_cy], 
              fill=(46, 125, 50, 255), width=hand_width)
    
    # Save the icon
    result.save(filename, 'PNG')
    print(f"Created {filename} ({size}x{size})")

if __name__ == "__main__":
    # Create icons
    create_icon(192, "icon-192.png")
    create_icon(512, "icon-512.png")
    print("\nIcons created successfully!")
    print("The app is ready to use!")
