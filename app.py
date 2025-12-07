import os
import uuid
from flask import Flask, render_template, request, url_for
from PIL import Image, ImageDraw, ImageFont

app = Flask(__name__)

# mapa, kjer shranjujemo generirane meme
MEME_FOLDER = os.path.join("static", "memes")
os.makedirs(MEME_FOLDER, exist_ok=True)


def draw_text_with_outline(draw, text, position, font, fill, outline_fill, outline_width):
    x, y = position
    for dx in range(-outline_width, outline_width + 1):
        for dy in range(-outline_width, outline_width + 1):
            if dx == 0 and dy == 0:
                continue
            draw.text((x + dx, y + dy), text, font=font, fill=outline_fill)
    draw.text((x, y), text, font=font, fill=fill)


def generate_meme(image_file, top_text, bottom_text):
    image = Image.open(image_file).convert("RGB")
    width, height = image.size

    bar_height = int(height * 0.20)

    new_height = height + bar_height * 2
    new_image = Image.new("RGB", (width, new_height), "white")

    new_image.paste(image, (0, bar_height))

    draw = ImageDraw.Draw(new_image)

    font_size = int(bar_height * 0.8)

    try:
        font = ImageFont.truetype("Impact.ttf", font_size)
    except:
        font = ImageFont.load_default()

    top_text = top_text.upper()
    bottom_text = bottom_text.upper()

    def center_text(text, y):
        text_bbox = draw.textbbox((0, 0), text, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        x = (width - text_width) / 2
        return x, y

    if top_text.strip():
        text_bbox = draw.textbbox((0, 0), top_text, font=font)
        text_height = text_bbox[3] - text_bbox[1]
        x_top, y_top = center_text(top_text, (bar_height - text_height) / 2)
        draw.text((x_top, y_top), top_text, font=font, fill="black")

    if bottom_text.strip():
        text_bbox = draw.textbbox((0, 0), bottom_text, font=font)
        text_height = text_bbox[3] - text_bbox[1]
        x_bottom, y_bottom = center_text(
            bottom_text,
            new_height - bar_height + (bar_height - text_height) / 2
        )
        draw.text((x_bottom, y_bottom), bottom_text, font=font, fill="black")

    # Shrani meme
    filename = f"meme_{uuid.uuid4().hex}.png"
    filepath = os.path.join(MEME_FOLDER, filename)
    new_image.save(filepath, format="PNG")

    return filename



@app.route("/", methods=["GET", "POST"])
def index():
    meme_url = None

    if request.method == "POST":
        uploaded_file = request.files.get("image")
        top_text = request.form.get("top_text", "")
        bottom_text = request.form.get("bottom_text", "")

        if uploaded_file and uploaded_file.filename:
            meme_filename = generate_meme(uploaded_file, top_text, bottom_text)
            meme_url = url_for("static", filename=f"memes/{meme_filename}")

    return render_template("index.html", meme_url=meme_url)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
