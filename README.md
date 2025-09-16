# WiFi Credential QR Code STL generator

This project provides a simple script to convert credentials into an STL file. This allows for the creation of physical tokens containing QR codes that don't require cloud storage of sensitive information.

## Overview

The script takes a WiFi SSID and password, generates a QR code for the network credentials, and then converts the QR code image into a 3D STL model. This can be useful for securely distributing WiFi credentials or other secrets without storing them online.

## Requirements

This script requires the following Python packages:

- [segno](https://pypi.org/project/segno/): For generating QR codes.
- [pic2stl](https://pypi.org/project/pic2stl/): For converting images to STL files.

## Usage

1. Make sure the required Python packages are installed. You can use pip to install them:
   ```bash
   pip install segno pic2stl
   ```

2. Modify the script to include your own WiFi SSID and password:
   ```python
   wifiSSID = "your_wifi_ssid"
   wifiPass = "your_wifi_password"
   ```

3. Run the script:
   ```bash
   python your_script.py
   ```

4. The script will generate two files:
   - A PNG image of the  code: `<wifiSSID>_WiFi-QR.png`
   - An STL file: `<wifiSSID>_WiFi-QR.stl`

5. Use your slicer or CAD tool of choice to modify the generated STL file to suit your needs.

## Notes

- Ensure the WiFi credentials are correct before generating the code.
- The STLs generated are intended for implementation to suit your needs. Set "add_base=" to True on line 10 to have a ready to print QR Code.
  
## Disclaimer

This is a simple solution for creating physical representations of QR codes for offline use. Always handle WiFi credentials with care and personal discretion.
