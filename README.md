# Duplicate File Locater and Remover 
This desktop application allows an easy file comparison based on their SHA256 hash value.

## Usage
![](https://github.com/SGuenther7/HashCalcer/blob/master/pics/insert1.png)
Drag and drop one or more files/directories at once onto the window.
The application will now recursively search for every file, and calculate a single SHA256 hash value from them.

The hash value of the next file(s) are compared and the color-coded result will appear in the bottom left corner.
![](https://github.com/SGuenther7/HashCalcer/blob/master/pics/result.png)

## Prerequisites for running the code itself
programmed with Python 3.12 and the following packages:
- [PyQt6](https://pypi.org/project/PyQt6/)
