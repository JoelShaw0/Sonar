from abc import ABC, abstractmethod
from models import ScanResult, Finding, Severity
from pathlib import Path
import json, csv, logging

class Reporter(ABC):
    def __init__(self, scan_result: ScanResult, output_file_dest: Path | None = None) -> None:
        self.scan_result = scan_result
        if output_file_dest is None:
            self.output_file_dest = Path("scans/")
        else:
            self.output_file_dest = output_file_dest

    def standardize_findings_format(self, finding: Finding) -> dict[str, str | int | Severity]:
        return {"File Path": str(finding.file_path), "Line Number": finding.line_num, "Rule Identifier": finding.rule_id, "Severity Level": finding.severity_level.value, "Sanitized Text": finding.sanitized_text}

    def check_output_directory(self) -> None:
        if self.output_file_dest.parent.is_dir():
            return
        self.output_file_dest.parent.mkdir(parents=True, exist_ok=True)

    @abstractmethod
    def export(self):
        pass

class JSONReporter(Reporter):
    def __init__(self, scan_result: ScanResult, output_file_dest: Path | None = None) -> None:
        super().__init__(scan_result, output_file_dest)

    def export(self) -> None:
        low_count, mid_count, high_count = self.scan_result.get_severity_count()
        counter = 0
        self.check_output_directory()

        report = {"Summary": {
                    "Target Directory Searched": self.scan_result.target_search_dir,
                    "Timestamp of Scan": self.scan_result.scan_timestamp,
                    "Scanned File Count": self.scan_result.scanned_file_count,
                    "Skipped File Count": self.scan_result.skipped_file_count,
                    "Total Low Severity Counts": low_count,
                    "Total Mid Severity Counts":mid_count,
                    "Total High Severity Counts": high_count},
                "Findings": {}}
        for finding in self.scan_result.collection_of_findings:
            counter += 1
            report["Findings"][f"Finding {counter}"] = self.standardize_findings_format(finding)
        try:
            with open(self.output_file_dest,'w', encoding="utf-8") as f:
                json.dump(report, f, default=str, indent=4)
        except PermissionError as e:
            logging.exception(f"Insufficient Permissions to write to the file: {e}")
        except OSError as e:
            logging.exception(f"OS had an error reading {self.output_file_dest}: {e}")
        except TypeError as e:
            logging.exception(f"Data failed to serialize correctly: {e}")

class CSVReporter(Reporter):
    def __init__(self, scan_result: ScanResult, output_file_dest: Path | None = None) -> None:
        super().__init__(scan_result, output_file_dest)

    def export(self) -> None:
        low_count, mid_count, high_count = self.scan_result.get_severity_count()

        self.check_output_directory()
        summary_fields = ['Target Directory Searched', 'Timestamp of Scan', 'Scanned File Count', 'Skipped File Count', 'Total Low Severity Counts', 'Total Mid Severity Counts', 'Total High Severity Counts']
        report_fields = ['File Path', 'Line Number', 'Rule Identifier', 'Severity Level', 'Sanitized Text']
        summary_data = [{"Target Directory Searched": self.scan_result.target_search_dir,
                            "Timestamp of Scan": self.scan_result.scan_timestamp,
                            "Scanned File Count": self.scan_result.scanned_file_count,
                            "Skipped File Count": self.scan_result.skipped_file_count,
                            "Total Low Severity Counts": low_count,
                            "Total Mid Severity Counts":mid_count,
                            "Total High Severity Counts": high_count}]
        report_data = [{}]
        for finding in self.scan_result.collection_of_findings:
            report_data.append(self.standardize_findings_format(finding))

        try:
            with open(self.output_file_dest, 'w', newline="", encoding="utf-8") as f:
                '''writer = csv.DictWriter(f, fieldnames=summary_fields)
                writer.writeheader()
                writer.writerows(summary_data)'''
                writer = csv.DictWriter(f, fieldnames=report_fields)
                writer.writeheader()
                writer.writerows(report_data)
        except PermissionError as e:
            logging.exception(f"Insufficient Permissions to write to the file: {e}")
        except OSError as e:
            logging.exception(f"OS had an error reading {self.output_file_dest}: {e}")
        except TypeError as e:
            logging.exception(f"Data failed to serialize correctly: {e}")

def reporter_factory(output_format: str, scan_result: ScanResult, output_file_dest: Path | None = None) -> Reporter:
    if output_format.lower() == "json":
        return JSONReporter(scan_result, output_file_dest)
    elif output_format.lower() == "csv":
        return CSVReporter(scan_result, output_file_dest)
    else:
        raise Exception("Invalid file format provided for output file type. Please specify either using a CSV or JSON format.")
