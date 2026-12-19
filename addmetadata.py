
from PIL import Image
from PIL.ExifTags import TAGS
import os
import time
import tempfile
from win32_setctime import setctime

BASE_DIR = r"X:/downloads/publicart/"

# EXIF tag IDs
TAG_ARTIST = 315
TAG_COPYRIGHT = 33432
TAG_MAKE = 271
TAG_MODEL = 272

for folder in os.listdir(BASE_DIR):
    folder_path = os.path.join(BASE_DIR, folder)

    if not os.path.isdir(folder_path):
        continue

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if not os.path.isfile(file_path):
            continue

        print(filename, folder)

        try:
            # Get creation time before modifying the file
            creation_time = time.ctime(os.path.getctime(file_path))

            # Open image
            with Image.open(file_path) as img:
                # Preserve existing EXIF data
                exif = img.getexif()

                # Set metadata
                exif[TAG_COPYRIGHT] = (
                    f"{folder} from kitsussite.ddns.net {creation_time}"
                )
                exif[TAG_ARTIST] = (
                    f"{folder} from The Corrupt System :3"
                )
                exif[TAG_MAKE] = folder
                exif[TAG_MODEL] = "kitsussite.ddns.net"

                # Save to temporary file first
                temp_path = file_path + ".tmp"

                img.save(
                    temp_path,
                    format=img.format,
                    exif=exif
                )

            # Replace original only after successful save
            setctime(temp_path,os.path.getctime(file_path))
            os.replace(temp_path, file_path)
            
            print("Successfully updated:", filename)

        except Exception as e:
            print("Error processing", filename, ":", e)

            # Clean up temporary file if necessary
            temp_path = file_path + ".tmp"
            if os.path.exists(temp_path):
                os.remove(temp_path)

    print("Finished processing:", folder)
