import os
import sys
from tkinter import Tk, filedialog
from typing import Optional, Tuple

import cv2
import rembg
from PIL import Image, UnidentifiedImageError

# Define ANSI color codes for prettier terminal output
class Colors:
    """A class to hold ANSI color codes for terminal output."""
    GREEN = '\033[92m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    ENDC = '\033[0m'

class ImageToolkit:
    """An object-oriented toolkit for various image processing tasks."""

    def __init__(self) -> None:
        """Initializes the toolkit and the Tkinter root window."""
        self.root = Tk()
        self.root.withdraw()  # Hide the main Tkinter window
        self.MODEL_PATH = "ESPCN_x4.pb"
        self.menu_options = {
            '1': ("Convert image format", self.convert_image_format),
            '2': ("Resize image", self.resize_image),
            '3': ("Compress image (for JPEG)", self.compress_image),
            '4': ("Upscale image (4x with AI)", self.upscale_image),
            '5': ("Remove background", self.remove_background),
            '6': ("Exit", self.exit_program),
        }

    # --- Helper Methods ---

    def _print_message(self, message: str, color: str = Colors.BLUE) -> None:
        """Prints a color-coded message."""
        print(f"{color}{message}{Colors.ENDC}")

    def _select_file(self, title: str) -> Optional[str]:
        """Opens a file dialog to select an image."""
        self._print_message(f"🔵 Opening file dialog: {title}...")
        self.root.attributes('-topmost', True)
        file_path = filedialog.askopenfilename(title=title, filetypes=[
            ("Image Files", "*.png *.jpg *.jpeg *.bmp *.webp"), ("All files", "*.*")])
        if not file_path:
            self._print_message("🟡 No file selected. Returning to main menu.", Colors.YELLOW)
            return None
        return file_path

    def _get_save_path(self, default_name: str, file_types: Tuple) -> Optional[str]:
        """Opens a file dialog to select a save location."""
        self._print_message("🔵 Opening file dialog to choose save location...")
        self.root.attributes('-topmost', True)
        save_path = filedialog.asksaveasfilename(initialfile=default_name, title="Save File As",
                                                  filetypes=file_types + (("All files", "*.*"),))
        if not save_path:
            self._print_message("🟡 Save operation cancelled.", Colors.YELLOW)
            return None
        return save_path

    # --- Core Functionality Methods ---

    def convert_image_format(self) -> None:
        """Converts an image from one format to another."""
        input_path = self._select_file("Select an image to convert")
        if not input_path: return

        self._print_message("Select the output format:\n1. PNG\n2. JPEG\n3. WEBP\n4. BMP")
        choice = input("Enter choice (1/2/3/4): ")

        format_map = {'1': ('PNG', '.png'), '2': ('JPEG', '.jpg'), '3': ('WEBP', '.webp'), '4': ('BMP', '.bmp')}
        if choice not in format_map:
            self._print_message("❌ Invalid format choice.", Colors.RED)
            return

        output_format, output_ext = format_map[choice]
        file_types = ((f"{output_format} files", f"*{output_ext}"),)
        output_path = self._get_save_path(f"converted_image{output_ext}", file_types)
        if not output_path: return

        try:
            with Image.open(input_path) as img:
                if output_format == 'JPEG' and img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                img.save(output_path, format=output_format)
            self._print_message(f"✅ Image successfully converted to {output_format} and saved to:\n   {output_path}", Colors.GREEN)
        except (UnidentifiedImageError, IOError) as e:
            self._print_message(f"❌ Error: {e}", Colors.RED)

    def resize_image(self) -> None:
        """Resizes an image, with an option to maintain aspect ratio."""
        input_path = self._select_file("Select an image to resize")
        if not input_path: return

        try:
            w_str = input("Enter new width (or 0 to maintain aspect ratio): ")
            h_str = input("Enter new height (or 0 to maintain aspect ratio): ")
            new_width, new_height = int(w_str), int(h_str)

            if new_width == 0 and new_height == 0:
                self._print_message("❌ Cannot set both width and height to 0.", Colors.RED)
                return
            
            with Image.open(input_path) as img:
                original_width, original_height = img.size
                if new_width == 0:
                    aspect_ratio = original_width / original_height
                    new_width = int(new_height * aspect_ratio)
                elif new_height == 0:
                    aspect_ratio = original_height / original_width
                    new_height = int(new_width * aspect_ratio)

                _, ext = os.path.splitext(input_path)
                output_path = self._get_save_path(f"resized_{new_width}x{new_height}{ext}", ((f"Image files", f"*{ext}"),))
                if not output_path: return
                
                resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
                resized_img.save(output_path)
                self._print_message(f"✅ Image resized to {new_width}x{new_height} and saved to:\n   {output_path}", Colors.GREEN)

        except ValueError:
            self._print_message("❌ Invalid input. Please enter valid integers.", Colors.RED)
        except (UnidentifiedImageError, IOError) as e:
            self._print_message(f"❌ Error: {e}", Colors.RED)

    def compress_image(self) -> None:
        """Compresses a JPEG image by adjusting its quality."""
        input_path = self._select_file("Select an image to compress")
        if not input_path: return

        try:
            quality = int(input("Enter compression quality (1-95, where 95 is best): "))
            if not 1 <= quality <= 95:
                self._print_message("❌ Quality must be between 1 and 95.", Colors.RED)
                return
        except ValueError:
            self._print_message("❌ Invalid input. Please enter an integer.", Colors.RED)
            return

        output_path = self._get_save_path("compressed_image.jpg", (("JPEG files", "*.jpg"),))
        if not output_path: return

        try:
            with Image.open(input_path) as img:
                if img.mode in ('RGBA', 'P'):
                    img = img.convert('RGB')
                img.save(output_path, 'JPEG', quality=quality, optimize=True)
            self._print_message(f"✅ Image compressed with quality {quality} and saved to:\n   {output_path}", Colors.GREEN)
        except (UnidentifiedImageError, IOError) as e:
            self._print_message(f"❌ Error: {e}", Colors.RED)

    def upscale_image(self) -> None:
        """Upscales an image using an ESPCN AI model."""
        if not os.path.exists(self.MODEL_PATH):
            self._print_message(f"❌ Model file '{self.MODEL_PATH}' not found!", Colors.RED)
            self._print_message("   Please download it and place it in the same folder as this script.", Colors.YELLOW)
            return

        input_path = self._select_file("Select an image to upscale")
        if not input_path: return

        _, ext = os.path.splitext(input_path)
        output_path = self._get_save_path(f"upscaled_image{ext}", ((f"Image files", f"*{ext}"),))
        if not output_path: return

        try:
            self._print_message("🔵 Upscaling image... this may take a moment.", Colors.BLUE)
            sr = cv2.dnn_superres.DnnSuperResImpl_create()
            sr.readModel(self.MODEL_PATH)
            sr.setModel("espcn", 4)
            image = cv2.imread(input_path)
            if image is None:
                self._print_message("❌ Failed to read image with OpenCV.", Colors.RED)
                return
            result = sr.upsample(image)
            cv2.imwrite(output_path, result)
            self._print_message(f"✅ Image successfully upscaled 4x and saved to:\n   {output_path}", Colors.GREEN)
        except Exception as e:
            self._print_message(f"❌ An error occurred during upscaling: {e}", Colors.RED)

    def remove_background(self) -> None:
        """Removes the background from an image using the rembg library."""
        input_path = self._select_file("Select image for background removal")
        if not input_path: return

        output_path = self._get_save_path("no-background.png", (("PNG files", "*.png"),))
        if not output_path: return

        try:
            self._print_message("🔵 Removing background... please wait.", Colors.BLUE)
            with open(input_path, 'rb') as i, open(output_path, 'wb') as o:
                input_data = i.read()
                output_data = rembg.remove(input_data)
                o.write(output_data)
            self._print_message(f"✅ Background removed and saved to:\n   {output_path}", Colors.GREEN)
        except Exception as e:
            self._print_message(f"❌ An error occurred: {e}", Colors.RED)

    def exit_program(self) -> None:
        """Prints a goodbye message and exits the program."""
        self._print_message("Exiting program. Goodbye! 👋", Colors.YELLOW)
        sys.exit()

    def run(self) -> None:
        """The main loop to display the menu and handle user choices."""
        while True:
            print("\n" + "="*40)
            print("--- 🖼️  Image Processing Toolkit ---")
            print("="*40)
            for key, (description, _) in self.menu_options.items():
                print(f"{key}. {description}")
            print("="*40)

            choice = input("Enter your choice: ")
            action = self.menu_options.get(choice)

            if action:
                action[1]()  # Call the associated method
            else:
                self._print_message("❌ Invalid choice. Please select a valid option.", Colors.RED)
            input("\nPress Enter to continue...")

if __name__ == "__main__":
    toolkit = ImageToolkit()
    toolkit.run()