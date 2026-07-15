# File Protection Utility

File Protection Utility is a simple Python program that converts a file into a protected format using Base64 encoding and restores it back to its original form when required.

## Features

- Protects any file by encoding its contents.
- Restores the original file by decoding it.
- Simple command-line interface.
- Supports all files

##Run:

```bash
python file_protection.py
```


## Example

### Protect a File

```
File Protection Utility
1. Protect File
2. Restore File

Enter your choice (1/2): 1
Enter file name: sample.txt

File protected successfully!
Saved as: sample.txt.protected
```

### Restore a File

```
File Protection Utility
1. Protect File
2. Restore File

Enter your choice (1/2): 2
Enter protected file name: sample.txt.protected

File restored successfully!
Saved as: restored_sample.txt
```
