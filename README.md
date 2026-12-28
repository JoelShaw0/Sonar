## Table of Contents
- [Introduction](#introduction)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Usage & Examples](#usage--examples)

## Introduction
The Sonar CLI Vulnerability Scanner is a modular, object-oriented Python CLI tool that scans project directories for insecure plaintext protocols and hard-coded credentials across configuration, environment, and log files. The project was built solely in python and exhibits the following features:
- Polymorphic Rule Engine & Automatic Sanitization: Evaluates files line by line against extensible rule classes covering plaintext protocols (HTTP, FTP, Telnet) and hardcoded credentials (API keys, generic secrets, and Bearer tokens) across Low, Medium, and High severity tiers. Uses regular expressions detect sensitive values and replace them with [SANITIZED] text at detection time so sensative secrets are not flowed down to the reports or logs.
- Efficient File Discovery: Walks target directories top-down to collect supported file types (.env, .yml, .yaml, .json, .conf, .config, .log) while removing ignored folders (.git, .venv, venv, __pycache__) and excluding its own report path to avoid self-scanning.
- Resilient Scan Engine: Reads the opening bytes of each file for binary format, preforms file related error handling, and invokes an progress callback to support the progress bar reported by the CLI.
- Swappable JSON & CSV Reporters: Uses an abstract base reporter and factory pattern to serialize findings into either a structured JSON report or CSV export.
- Comprehensive Diagnostics: Parses target, format, and output flags via argparse, renders a rich progress bar to show scan progress and results summary table, diagnostic logs are timestamped and placed into a dedicated logs/ directory. Additionally exit codes are used to indicate the results after program completion (2 - error handling exit, 1 - high findings were found, 0 - no high findings were found).

## Prerequisites
You will need to install the following on your machine to get the project up and running:
- Python v3.9.0 or higher
- Python Rich Library v15.0.0 or higher
## Setup
1. Clone the repository to your local machine:

```
git clone git@github.com:JoelShaw0/Sonar.git
```

2. Change into the project directory:

```
cd Sonar
```

3. Run sonar_cli.py

```py
python sonar_cli.py -t [target_dir] -f [json|csv] -o [output_file]
```
## Usage & Examples
``` python sonar_cli.py -[flags] [args]```

Flags: \
-t,--target (Required): Target Directory to scan for vulnerable files \
-f, --format (Required): Either json or csv strings accepted. File format of the resulting scan output. \
-o, --output (Optional): Output file name for the json or csv report to be saved. \
-h, --help (Optional): Display Help Menu \

Example 1: Result of a general scan with the -f flag set to csv

```py
python sonar_cli.py -t . -f csv
```
<p align="center">
  <img width="2000" height="200" alt="image" src="https://github.com/user-attachments/assets/ebe76612-109e-4732-9f92-08476d3505a4" />
  
  <img width="603" height="152" alt="image" src="https://github.com/user-attachments/assets/09a26e5b-56e3-40d6-9f58-12d70ad75707" />
  
  <img width="1119" height="167" alt="image" src="https://github.com/user-attachments/assets/c9a86b43-1f6e-4143-b8d0-72a74d7fd41c" />
</p>

Example 2: Result of a general scan with the -f flag set to json
```py
python sonar_cli.py -t . -f json
```
<p align="center">
  <img width="2000" height="200" alt="image" src="https://github.com/user-attachments/assets/ebe76612-109e-4732-9f92-08476d3505a4" />
  
  <img width="1031" height="486" alt="image" src="https://github.com/user-attachments/assets/f77b5ee2-880e-45ca-86f2-fdb2f866cc96" />
</p>

