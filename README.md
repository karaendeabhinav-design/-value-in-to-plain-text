# InputForge - Test Input Generator# LanServeGUI



A safe, standalone desktop application for generating various types of test input values for authorized software testing and development.A secure, single-user desktop tool for Kali Linux to run a simple local HTTP(S) file server.



## Legal & Ethical Warning**Disclaimer:** This tool is for legitimate file sharing on **trusted local networks only**. Do not expose this server to the internet or run it on untrusted networks like public Wi-Fi. The developer is not responsible for misuse.



This tool is designed for **authorized software testing and development ONLY**. It is intended to help developers, QA testers, and security professionals generate predictable or random data to test the robustness of their own applications.## Features



-   **DO NOT** use this tool for any malicious purposes.- **Simple Interface:** Start and stop a file server with one click.

-   **DO NOT** use this tool to attack, probe, or test systems you do not own.- **Red & Black Theme:** A modern, dark UI tailored for Kali Linux aesthetics.

-   **DO NOT** use this tool without explicit, written permission from the system owner.- **Configurable:**

    - Set bind address (`auto`, `0.0.0.0`, `127.0.0.1`).

The user is solely responsible for the lawful and ethical use of this tool. The developers assume no liability and are not responsible for any misuse or damage.    - Choose any port (with warnings for privileged ports).

    - Select any directory to serve.

## Features- **Security:**

    - **TLS (HTTPS):** Support for serving files over HTTPS using a `.pem` certificate.

-   **Multiple Input Types:** Generate numeric, alphabetic, alphanumeric, hex, Base64, and custom charset strings.    - **Basic Authentication:** Protect your files with a username and password.

-   **Configurable:** Control the length (min/max) and quantity of the generated inputs.    - **Security Warnings:** The GUI provides explicit warnings when using insecure configurations (e.g., Basic Auth over HTTP).

-   **Deterministic Mode:** Use a seed to generate a reproducible set of values for consistent testing.- **Live Status:** See the server's state, accessible URLs, uptime, and active connections.

-   **Templates:** Includes basic templates for common test cases like incremental numbers and mock SQL-like patterns (for WAF/input validation testing, not for actual exploitation).- **Logging:** A real-time log panel shows incoming requests.

-   **Authorization Gate:** A mandatory checkbox requires the operator to confirm they have authorization before generating or exporting data.

-   **Preview & Export:** Preview the first 100 generated values directly in the app, copy all values to the clipboard, or export them to a TXT/CSV file.## Installation & Usage

-   **Local Logging:** Records generation events with a timestamp and operator name to a local log file (`inputforge_log.txt`) for accountability.

-   **Standalone & Safe:**### Prerequisites

    -   Runs entirely locally with no network connectivity.

    -   Does not perform any attacks or exploits.- Python 3.10+

    -   Built with Python's standard Tkinter library, requiring no external dependencies.- PySide6



## Installation & UsageInstall dependencies using pip:

```bash

### Prerequisitespip install PySide6

```

-   Python 3.10+

### Running the Application

That's it! No external packages are needed.

To run the application, simply execute the Python script:

### Running the Application

```bash

To run the application, simply execute the Python script from your terminal:python3 lanserve_gui.py

```

```bash

python3 inputforge.py### Creating a Desktop Launcher on Kali Linux

```

1.  Create a file named `lanserve-gui.desktop` in `~/.local/share/applications/`:

### How to Use

    ```ini

1.  **Configure Generation:**    [Desktop Entry]

    -   Select the `Input Type` from the dropdown. If you choose "Custom Charset," provide the characters to use.    Version=1.0

    -   Set the `Length` range (minimum and maximum).    Name=LanServeGUI

    -   Set the `Count` of values to generate.    Comment=Simple LAN File Server

    -   (Optional) Check `Deterministic Seed` and provide a number if you need the same sequence of values generated every time.    Exec=/usr/bin/python3 /path/to/your/lanserve_gui.py

2.  **Provide Operator Name:** Enter your name or identifier in the "Operator Name" field for logging purposes.    Icon=/path/to/an/icon.png

3.  **Confirm Authorization:** **You must check the box** that reads "I have written authorization to test the target system." The "Generate" and "Export" functions will not work otherwise.    Terminal=false

4.  **Generate:** Click the "Generate" button. The preview area will populate with the first 100 values.    Type=Application

5.  **Copy or Export:**    Categories=Network;FileTransfer;

    -   Click "Copy All" to copy the entire generated list to your clipboard.    ```

    -   Click "Export to File..." to save the entire list to a `.txt` or `.csv` file.

2.  Replace `/path/to/your/lanserve_gui.py` with the actual absolute path to the script.

## License3.  Make the launcher executable: `chmod +x ~/.local/share/applications/lanserve-gui.desktop`.

4.  You should now find "LanServeGUI" in your application menu.

This project is licensed under the MIT License. See the `LICENSE` file for details.

## Security Notes

- **Firewall:** If you have a firewall like `ufw` enabled, you must open the port you intend to use. For example, to open port 8080:
  ```bash
  sudo ufw allow 8080/tcp
  ```
- **TLS:** For any sensitive files, it is **highly recommended** to use TLS. You can generate a self-signed certificate for local use with OpenSSL:
  ```bash
  openssl req -x509 -newkey rsa:4096 -keyout key.pem -out cert.pem -sha256 -days 365 -nodes
  # Then combine them into one file for LanServeGUI
  cat key.pem cert.pem > server.pem
  ```
  Use the generated `server.pem` file in the GUI.
- **Basic Authentication:** This method is not secure over plain HTTP. Only use it in combination with TLS.

## Packaging (Advanced)

### Building a Debian (.deb) package

Creating a `.deb` package provides a clean way to install, manage, and remove the application.

1.  **Organize files:** Create a directory structure for your package.
    ```
    lanserve-gui-deb/
    ├── DEBIAN
    │   └── control
    └── usr
        ├── bin
        │   └── lanserve-gui
        └── share
            ├── applications
            │   └── lanserve-gui.desktop
            └── lanserve-gui
                ├── lanserve_gui.py
                └── theme.qss
    ```

2.  **`DEBIAN/control` file:** This file contains metadata about your package.
    ```
    Package: lanserve-gui
    Version: 1.0.0
    Section: net
    Priority: optional
    Architecture: all
    Depends: python3, python3-pyside6
    Maintainer: Your Name <you@example.com>
    Description: A simple, secure GUI for sharing files on a LAN.
     This tool provides a graphical interface to start and stop a local HTTP/S
     file server. It is intended for use on trusted networks only.
    ```

3.  **`usr/bin/lanserve-gui`:** This is the executable script.
    ```bash
    #!/bin/bash
    /usr/bin/python3 /usr/share/lanserve-gui/lanserve_gui.py "$@"
    ```
    Make it executable: `chmod +x usr/bin/lanserve-gui`.

4.  **Copy your application files:**
    - Copy `lanserve_gui.py` and `theme.qss` into `usr/share/lanserve-gui/`.
    - Create a `.desktop` file in `usr/share/applications/` with the correct `Exec` path (`Exec=lanserve-gui`).

5.  **Build the package:**
    ```bash
    dpkg-deb --build lanserve-gui-deb
    ```
    This will create `lanserve-gui-deb.deb`, which can be installed with `sudo dpkg -i lanserve-gui-deb.deb`.

---
*This project was initiated with the assistance of an AI coding agent.*
