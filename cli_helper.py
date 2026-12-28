import argparse
from pathlib import Path
from rich.console import Console
from rich.table import Table
from models import ScanResult

def get_arguments() -> tuple[str, str, str]:
    parser = argparse.ArgumentParser()
    parser.add_argument("-f", "--format", help="Format results in JSON or CSV output format", required=True, type=str.lower, default="json", choices=["json", "csv"])
    parser.add_argument("-t", "--target", help="Input Path for directory to search", required=True)
    parser.add_argument("-o", "--output", help="Name of CSV/JSON Report File", required=False)
    args = parser.parse_args()
    return args.target, args.format, args.output

def format_arguments(target_arg: str, format_arg: str, output_file_arg: str) -> tuple[Path, str, Path | None]:
    if output_file_arg is None:
        return Path(target_arg).resolve(), format_arg, None
    else:
        return Path(target_arg).resolve(), format_arg, Path(output_file_arg)
    
def display_table_results(console: Console, scan_results: ScanResult, low_count: int, mid_count: int, high_count: int, log_path: Path, output_file_path) -> None:
    table = Table(title="Sonar Scan Results")

    table.add_column("Scanned File Count", style="cyan")
    table.add_column("Skipped File Count", style="magenta")
    table.add_column("Number of Low Findings", style="green")
    table.add_column("Number of Medium Findings", style="green")
    table.add_column("Number of High Findings", style="green")
    table.add_column("Path to Log File", style="green")
    table.add_column("Path to CSV/JSON Report", style="green")

    table.add_row(f"{scan_results.scanned_file_count}", f"{scan_results.skipped_file_count}", f"{low_count}", f"{mid_count}", f"{high_count}", f"{log_path}", f"{output_file_path}")
    console.print(table)