import os
from fabric import Connection
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

HOST = os.getenv("HOST")
USER = os.getenv("USER")
SSH_KEY = os.getenv("SSH_KEY")
SSH_PASSPHRASE = os.getenv("SSH_PASSPHRASE")
DB_NAME = os.getenv("DB_NAME")
LOCAL_DUMP = os.getenv("LOCAL_DUMP", "dump.sql")
REMOTE_DUMP = f"/home/{USER}/dump.sql"

# SSH connection
connection = Connection(
    host=HOST,
    user=USER,
    connect_kwargs={
        "key_filename": SSH_KEY,
        "passphrase": SSH_PASSPHRASE
    }
)

def run_safe(command, description):
    """Run a command and print description. Exit on error."""
    print(f"\n{description}...")
    try:
        connection.run(command, pty=True)
    except Exception as e:
        print(f"Error: {e}")
        exit(1)

def install_mysql():
    run_safe("sudo apt update -y", "Updating apt repositories")
    run_safe("sudo apt install mysql-server -y", "Installing MySQL server")

def create_database():
    run_safe(
        f'sudo mysql -e "CREATE DATABASE IF NOT EXISTS {DB_NAME};"',
        f"Creating database {DB_NAME}"
    )

def upload_dump():
    print(f"\nUploading {LOCAL_DUMP} to remote server...")
    try:
        connection.put(LOCAL_DUMP, REMOTE_DUMP)
        print("Upload complete")
    except Exception as e:
        print(f"Error uploading dump: {e}")
        exit(1)

def import_dump():
    run_safe(f"sudo mysql {DB_NAME} < {REMOTE_DUMP}", f"Importing dump into {DB_NAME}")

def verify():
    print("\nVerifying database tables...")
    run_safe(f'sudo mysql -e "USE {DB_NAME}; SHOW TABLES;"', f"Tables in {DB_NAME}")

def deploy():
    print("\n=== Starting Deployment ===")
    install_mysql()
    create_database()
    upload_dump()
    import_dump()
    verify()
    print("\n=== Deployment Complete ===")

if __name__ == "__main__":
    deploy()
