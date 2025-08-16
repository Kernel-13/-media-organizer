import colorama
from colorama import Fore, Back, Style
from datetime import datetime
import argparse
import shutil
import os

colorama.init(autoreset=True)


def scan_source(path, types):
	res = []
	for item in os.scandir(path):
		if item.is_file() and item.name.endswith(tuple(types)):
			res.append(item)
	return res

def rename_files(files, path, dry_run = False):
	for file in files:
		date_info = datetime.fromtimestamp(os.path.getctime(file.path))
		dated_folder = date_info.strftime("%Y-%m-%d")
		name, extension = os.path.splitext(file.name)
		base_name = date_info.strftime("%Y-%m-%d_%H-%M-%S")
		new_filename = base_name

		counter = 1
		while True:
			final_filename = new_filename + extension
			final_path = os.path.join(path, dated_folder, final_filename)

			if not os.path.isfile(final_path):
				break

			counter += 1
			new_filename = base_name + '_' + str(counter)

		print(f"  {Fore.GREEN}✔ {file.name} -> {final_path}{Style.RESET_ALL}")

		if not dry_run:
			os.makedirs(os.path.dirname(final_path), exist_ok=True)
			shutil.move(file.path, final_path)
		

def main():
	parser = argparse.ArgumentParser(
		description=Fore.CYAN + "Organize media files into a YYYY/MM/DD directory structure." + Style.RESET_ALL
	)

	# 1. Source Directory (required)
	parser.add_argument(
		"-s", "--source",
		required=True,
		help="The source directory containing the media files to organize."
	)

	# 2. Destination Directory (optional)
	parser.add_argument(
		"-d", "--destination",
		default="organized_media",
		help="The destination directory for the organized media files. (default: 'organized_media')"
	)

	# 3. File Types (optional)
	parser.add_argument(
		"-t", "--types",
		default="jpg,jpeg,png,mp4,mov",
		help="Comma-separated list of file extensions to include. (default: 'jpg,jpeg,png,mp4,mov')"
	)

	# 4. Dry Run (optional)
	parser.add_argument(
		"-r", "--dry-run",
		action="store_true",
		help="Show what the script would do without actually moving any files."
	)

	args = parser.parse_args()

	source_dir = args.source
	dest_dir = args.destination
	file_types = ['.' + ext.lower() for ext in args.types.split(',')]
	dry_run_mode = args.dry_run

	print(f"\n{Back.BLUE + Fore.WHITE} --- MEDIA ORGANIZER --- {Style.RESET_ALL}")
	print(f"Source Directory: {Fore.YELLOW}{source_dir}{Style.RESET_ALL}")
	print(f"Destination Directory: {Fore.YELLOW}{dest_dir}{Style.RESET_ALL}")
	print(f"File Types to include: {Fore.YELLOW}{file_types}{Style.RESET_ALL}")
	print(f"Dry Run Mode: {Fore.YELLOW}{dry_run_mode}{Style.RESET_ALL}\n")

	reply = input(f"{Fore.CYAN}Do you wish to proceed with the renaming? (y/n): {Style.RESET_ALL}").lower()
	print()

	if reply.lower().startswith('y'):

		files = scan_source(source_dir, file_types)
		total_files_found = len(files)
		files_renamed = 0

		for file in files:
			try:
				rename_files([file], dest_dir, dry_run_mode)
				files_renamed += 1
			except Exception as e:
				print(f"{Fore.RED}Error processing {file.name}: {e}{Style.RESET_ALL}")

		print(f"\n{Back.GREEN + Fore.BLACK} --- FINISHED --- {Style.RESET_ALL}")
		print(f"Total files found: {Fore.GREEN}{total_files_found}{Style.RESET_ALL}")
		print(f"Files processed: {Fore.GREEN}{files_renamed}{Style.RESET_ALL}")
		if dry_run_mode:
			print(f"{Fore.YELLOW}Note: This was a dry run. No files were actually moved.{Style.RESET_ALL}")

if __name__ == "__main__":
	main()