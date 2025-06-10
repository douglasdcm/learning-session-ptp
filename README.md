# Learn Page Transactions Pattern (PTP)
The intent of this pattern is to simplify test automation. It was inspired by Page Objects, App Actions, and Screenplay. Page Transactions focus on the operations (transactions) a user can perform on an application, such as Login, Logout, or Submit Forms.

Reference: https://guara.readthedocs.io/en/latest/index.html

This project has a simple test organized in PTP and implemented with Selenium. The user can extend the test with new transactions or asserions, force errors, check and configure the logs and so on.

## Installation
```
# Python 3.8+
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
## Exceution
```
python -m pytest
```
