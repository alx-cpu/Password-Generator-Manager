# Password Generator & Manager
A desktop application built using PyQt5 that allows users to:

- Generate secure passwords and check password strength
-  Save login credentials (service, username, password)
-  View previously stored passwords
- Copy generated password to clipboard
## Features
Password Generator
- Adjustable password length (8–20 chars)
- Uses uppercase, lowercase, numbers, special characters
- Strength indicator based on entropy
- Copy to clipboard option

Password Manager
- Save passwords in a local database
- Detects duplicates
- Retrieve password by service and username

## Installation
1. Clone the repository:
```bash
git clone https://github.com/.../git@github.com:alx-cpu/Password-Generator-Manager.git
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

1. Run the application:

```bash
python password_generator_app.py 
```
 OR
```bash
run password_generator_app.exe
```
2. In the **Password generator** window:
  - set the length of password using slider
  - press **Generate** button
  - open **Options** menu and select: 
     - **Save** 
     - **View** 

3. In **Save Password** window:
 - Generate a password (or type your own)
- Enter:
  - **Service name** (e.g., `github`)
  - **Username** (e.g., `user`)
  - **Password** (auto-filled if generated)
- Click **Save**
- If the entry already exists, you will be asked to **update or cancel**

4. In **View Password** window:
- Enter:
  - **Service name** (e.g., `github`)
  - **Username** (e.g., `user`)
- Click **View**
- The stored password will be displayed 
- If no password exists for the given credentials, an **error message** will appear

![app_record-ezgif com-video-to-gif-converter](https://github.com/user-attachments/assets/7871f7f9-8906-40b2-800a-b80d5109a72d)

## Dependencies

- Python == 3.9.12
- cryptography == 46.0.3
- PyQt5 >= 5.15.9
