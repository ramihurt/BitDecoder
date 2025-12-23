import configparser
from colorama import Fore, init

config = configparser.ConfigParser()
config.read('environment.ini')

init(autoreset=True)

_gui_app = None  # will be set by MqttLogGui when GUI is created
_in_log = False

def set_gui_app(gui_app):
    global _gui_app
    _gui_app = gui_app

def log(log_message, level="INFO"):
    """
    If test UI is enabled and GUI is attached, send to GUI; else print to stdout.
    """
    global _in_log
    if _in_log:
        print(f"[{level}] {log_message}")
        return
    _in_log = True
    try:
        use_gui = False
        if use_gui and _gui_app is not None:
            # Call GUI's log method with positional args to avoid keyword signature issues
            _gui_app.log(log_message, level)
            return

        if level == "DEBUG":
            print(Fore.CYAN + str(log_message))
        elif level == "INFO":
            print(Fore.GREEN + str(log_message))
        elif level == "WARNING":
            print(Fore.YELLOW + str(log_message))
        elif level == "ERROR":
            print(Fore.RED + str(log_message))
        else:
            print(str(log_message))
    finally:
        _in_log = False