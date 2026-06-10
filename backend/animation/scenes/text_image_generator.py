# backend/animation/scenes/text_image_generator.py

from PIL import Image, ImageDraw, ImageFont
import textwrap
import os


class TextImageGenerator:
    def __init__(self, width=1280, height=720, font_size=60):
        self.width = width
        self.height = height
        self.font_size = font_size

        # Use our downloaded font directly
        font_path = os.path.join(
            os.path.dirname(__file__),
            "..",
            "..",
            "fonts",
            "NotoSansDevanagari-Regular.ttf"
        )
        font_path = os.path.normpath(font_path)

        try:
            self.font = ImageFont.truetype(
                font_path,
                self.font_size
            )
            print(
                f"Successfully loaded Hindi font from: {font_path}",
                flush=True
            )
        except IOError:
            print(
                "WARNING: Could not find the font in /backend/fonts/. Using default.",
                flush=True
            )
            self.font = ImageFont.load_default()

    def _wrap_text(self, text, max_chars_per_line):
        wrapper = textwrap.TextWrapper(width=max_chars_per_line)
        word_list = wrapper.wrap(text=text)
        return "\n".join(word_list)

    def generate_step_image(
        self,
        hindi_text: str,
        step_number: int,
        output_path: str
    ) -> str:

        background_color = (13, 27, 42)
        text_color = (255, 255, 255)

        img = Image.new(
            "RGB",
            (self.width, self.height),
            color=background_color
        )

        draw = ImageDraw.Draw(img)

        wrapped_text = self._wrap_text(
            hindi_text,
            max_chars_per_line=25
        )

        bbox = draw.textbbox(
            (0, 0),
            wrapped_text,
            font=self.font
        )

        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = (self.width - text_width) // 2
        y = (self.height - text_height) // 2

        draw.text(
            (x, y),
            wrapped_text,
            font=self.font,
            fill=text_color
        )

        # Step number label
        step_indicator = f"पग {step_number}"

        try:
            if hasattr(self.font, "path"):
                small_font = ImageFont.truetype(
                    self.font.path,
                    self.font_size // 2
                )
            else:
                small_font = self.font
        except Exception:
            small_font = self.font

        draw.text(
            (40, 40),
            step_indicator,
            font=small_font,
            fill=(229, 168, 50)
        )

        os.makedirs(
            os.path.dirname(output_path),
            exist_ok=True
        )

        img.save(output_path)

        print(
            f"Image generated for Step {step_number} at: {output_path}",
            flush=True
        )

        return output_path