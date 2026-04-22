import sys
import os
import site


def is_virtual() -> bool:
    return sys.prefix != sys.base_prefix


if __name__ == "__main__":
    if is_virtual():
        pkg = site.getsitepackages()
        print("MATRIX STATUS: Welcome to the construct")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {os.path.basename(sys.prefix)}")
        print(f"Environment Path: {sys.prefix}")
        print("SUCCESS: You’re in an isolated environment!\n"
              "Safe to install packages without affecting\n"
              "the global system.")
        print("Package installation path:")
        print(pkg[0] if pkg else "unknown")
    else:
        print("MATRIX STATUS: You’re still plugged in")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment:  None detected")
        print("WARNING: You’re in the global environment!\n"
              "The machines can see everything you install.")
        print("To enter the construct, run:")
        print("python -m venv matrix_env\n"
              "source matrix_env/bin/activate # On Unix\n"
              "matrix_env\\Scripts\\activate # On Windows\n"
              "Then run this program again.")
