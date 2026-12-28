## Table of Contents
- [Introduction](#introduction)
- [Prerequisites](#prerequisites)
- [Setup](#setup)
- [Usage & Examples](#usage--examples)

## Introduction
...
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
python sonar_cli.py  -(flags)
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

