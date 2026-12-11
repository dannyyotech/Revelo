Revelo

See the passwords of Wi-Fi networks saved on your Windows PC, without touching the command prompt.

Revelo is a small, open-source Windows app. It does what netsh wlan show profile name="Wi-Fi Name" key=clear does, but shows everything in a simple window: every saved network, its password, and its security type, in one list.

Features
Lists every Wi-Fi network your PC has connected to
Shows each network's saved password in plain text
Search by network name
Show or hide passwords with one checkbox
Double-click a row to copy its password
No command prompt, no typing, no install
Download
Go to the Releases page.
Download Revelo.exe from the latest release.
Double-click it to run.

No installation and no Python required.

How to use
Open Revelo. It reads your saved networks automatically.
Find your network in the list, or type its name in the search box.
Read the password, or double-click the row to copy it.
Click Refresh if you've connected to a new network since opening the app.
Privacy
Revelo only reads Wi-Fi information that is already saved on the PC it is running on.
It does not connect to the internet, upload anything, or collect any data.
The whole source code is in this repository, so you can read exactly what it does. It is one file: revelo.py.
Frequently asked questions

Windows says "Windows protected your PC" or my antivirus flags it. Why? Revelo is a new, unsigned app, and tools that display saved passwords are often flagged automatically, even when they are harmless. You can check the source code yourself, or build the app from source (see below) instead of using the download.

A password shows up blank. Some networks need administrator rights to reveal their password. Right-click Revelo.exe and choose Run as administrator.

A network says "(open network / no password)". That network has no saved password, which is normal for open Wi-Fi.

Does it work on Mac, Linux or phones? No. Revelo uses the Windows netsh command, so it works on Windows only.

It shows no networks, or the wrong labels. Revelo currently reads the English-language output of netsh. On a Windows set to another language it may not find the networks. Contributions to support other languages are welcome.

Build from source

You need Python installed on Windows.

Run it directly:

py revelo.py

Or build your own Revelo.exe:

py -m pip install pyinstaller
py -m PyInstaller --onefile --noconsole --name Revelo revelo.py

The finished app will be in the dist folder. You can also just double-click build_revelo.bat.

Responsible use

Revelo is meant for recovering the Wi-Fi passwords of your own computer, for example when you need to connect a new phone to a network you've forgotten the password to. Only use it on PCs you own or have permission to use.

Contributing

Bug reports and pull requests are welcome. Open an issue to suggest a feature or report a problem.

License

Released under the MIT License. When you create the repository, you can pick MIT from the "Add license" option on GitHub.

Built by Daniel Adunmo.
