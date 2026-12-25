# Account File Creator (account-file.py)

A simple Python script that creates a text file named `account.txt` and writes a list of account entries into it.

## What it does

The script opens (or creates) the file `account.txt` in write mode and writes the following lines:

102 Papa 123 John 100 Jonson


Notes

    If account.txt already exists, its previous content will be overwritten.
    The file is created in the same directory where the script is executed.




# Account Reader(account-file2.py)

A simple Python script that reads account information from a text file and displays the account number along with the surname of the account administrator.

## File Format

The script expects a file named `account.txt` in the same directory.  
Each line of the file must contain exactly two values separated by whitespace:
12345 Smith 67890 Johnson 11223 Williams

- First value: Account number  
- Second value: Surname of the account admin

## How to Run

1. Make sure you have Python 3 installed.
2. Place the `account.txt` file in the same folder as the script.
3. Run the script:

```bash
python account_reader.py

The account number is 12345 and the surname of the account admin is Smith
The account number is 67890 and the surname of the account admin is Johnson
The account number is 11223 and the surname of the account admin is Williams

Notes

    Lines that do not contain exactly two values are skipped and a warning is displayed.
    The script uses a context manager (with statement) for safe file handling.





