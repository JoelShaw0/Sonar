import cli_helper, log_setup, logging, sys
from rich import print
from rich.console import Console
from rich.progress import Progress
from pathlib import Path
from file_discovery import FileDiscovery
from rules import rule_factory
from scan_engine import ScanEngine
from reporter import reporter_factory

def main():
    target_arg, format_arg, output_file_arg = cli_helper.get_arguments()

    if format_arg is None and target_arg is None:
        raise Exception("Target and format arguements are needed to run scanner. Use -h or --help for help menu.")

    log_path = log_setup.log_setup()
    console = Console()

    console.print("[bold white]=======================================")
    console.print("[bold cyan]Welcome to the Sonar Vunerability Scanner.")
    console.print("[bold white]=======================================")
    
    formatted_target_arg, formatted_format_arg, formatted_output_file_arg = cli_helper.format_arguments(target_arg, format_arg, output_file_arg)

    if formatted_output_file_arg is None:
        formatted_output_file_arg = Path(f"scans/scan.{formatted_format_arg}").resolve()

    search_directory = FileDiscovery(None, None)
    try:
        files_to_scan = search_directory.resolve_files_for_search(formatted_target_arg, formatted_output_file_arg)
    except NotADirectoryError as e:
        logging.exception(f"Target File Directory {formatted_target_arg} is not a directory: {e}")
        console.print(f"Error: Target File Directory {formatted_target_arg} is not a directory: {e}")
        return 2
    new_scan_engine = ScanEngine(rule_factory())
    
    with Progress() as progress:
        task = progress.add_task("[cyan]Processing files...", total=len(files_to_scan))
        scan_results = new_scan_engine.scan_file(formatted_target_arg, files_to_scan, callback=lambda: progress.advance(task))


    export_results = reporter_factory(formatted_format_arg, scan_results, formatted_output_file_arg)
    try:
        export_results.export()
    except Exception as e:
        console.print(f"Received Error {e} when trying to export the report.")
        return 2

    low_count, mid_count, high_count = scan_results.get_severity_count()

    cli_helper.display_table_results(console, scan_results, low_count, mid_count, high_count, log_path, formatted_output_file_arg)

    if high_count > 0:
        return 1
    else:
        return 0


if __name__ == "__main__":
    sys.exit(main())