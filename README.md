### `media-organizer`

`media-organizer` is a command-line tool designed to automatically sort and rename media files (photos and videos) based on their creation date. The script reorganizes files from a source directory into a clean `YYYY/MM/DD` folder structure and renames each file to a consistent `YYYY-MM-DD_HH-MM-SS` format.

This project was developed to provide a practical solution for a common file management task.

-----

**Installation & Setup**

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Kernel-13/-media-organizer.git
    cd media-organizer
    ```
2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

-----

**Usage**

  * **Basic Usage**: Sorts files from a source directory into a new `organized_media` folder (the default destination).
    ```bash
    python main.py -s /path/to/your/source/folder
    ```
  * **Specify a Destination**: Allows you to specify a different destination folder for the organized files.
    ```bash
    python main.py -s /path/to/your/source/folder -d /path/to/your/destination/folder
    ```
  * **Dry Run Mode**: Shows what the script would do without actually moving any files. This is a crucial safety feature.
    ```bash
    python main.py -s /path/to/your/source/folder --dry-run
    ```
  * **Select File Types**: Processes only specific file extensions (e.g., only `.jpg` and `.png`).
    ```bash
    python main.py -s /path/to/your/source/folder -t jpg,png
    ```

-----

**Core Logic**

The script uses the `argparse` module for a robust command-line interface. It reads the creation date from file metadata to determine the new folder structure and filename. To prevent data loss when multiple files have the same timestamp, the script includes a naming conflict resolution feature that appends a counter to the filename (e.g., `2025-08-16_17-16-43_1.jpg`) until a unique name is found.
