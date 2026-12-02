# User Analysis

## Overview
Calculating user information from a given dataset. This information assists site administrators to understand user's interaction with the website

## Visuals
Number of users with a certain amount of logins. This graph also contrasts the individual from the median and mean amount of login rates on the website
![img.png](res/README_files/login_frequency_graph.png)

Displays the amount of users with the five most popular email addresses 
![img.png](res/README_files/email_graph.png)
## Setup & Installation

### 1. Prerequisites
**- Python 3.14**  
**- <ins>[UV](https://docs.astral.sh/uv/)</ins> package manager installed**

### 2. Clone
```bash
git clone https://github.com/AustralianBioCommons/aai-user-analysis-report.git
```

### 3. Sync the Virtual Environment
```bash
cd <directory>
```

```bash
uv sync
```

### 4. Launch Jupyter Lab
Start JupyterLab within the project's virtual environment
```bash
uv run jupyter lab
```

## Features
- Calculating the central tendency amount of logins
- Data visualisation
- Popular email addresses
- Enables site administrators to interpret user information efficiently

## Tools
- Python
- Pandas
- Seaborn
- Jupyter Lab
- UV package manager

