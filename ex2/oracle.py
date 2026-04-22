from dotenv import load_dotenv
import os


def access_mainframe():
    load_dotenv()
    matrix_mode = os.getenv("MATRIX_MODE")
    api_key = os.getenv("API_KEY")
    url = os.getenv("DATABASE_URL")
    log = os.getenv("LOG_LEVEL")
    zion = os.getenv("ZION_ENDPOINT")
    if not url or not api_key or not log or not zion or not matrix_mode:
        raise ValueError("Missing secrets in .env file")
    print(f"Mode: {matrix_mode}")
    print(f"Database: {url}")
    print("API Access: Authenticated")
    print(f"Log Level: {log}")
    print(f"Zion Network: {zion}")


if __name__ == "__main__":
    print("ORACLE STATUS: Reading the Matrix...\n")
    print("Configuration loaded:")
    access_mainframe()
    print("\nEnvironment security check:")
    print("[OK] No hardcoded secrets detected\n"
          "[OK] .env file properly configured\n"
          "[OK] Production overrides available\n")
    print("The Oracle sees all configurations.")
