Run the program
Navigate to root folder 
check pytest to collet the items to run 

Parallel  - pytest -m "android or ios" -n 2
ONLY IN IOS - pytest -m ios
only in Android - pytest -m Android



Get UDID of the device

Android - ADB devices
IOS - xcrun xctrace list devices




Device config stored in conftest.py