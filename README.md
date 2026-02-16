# Airbnb Database Remote Deployment

Automated script that installs MySQL on a remote server and imports the Airbnb database (7 tables: state, city, user, amenity, place, placeamenity, review).

## Quick Start

### 1. Install Dependencies

```bash
pip install fabric python-dotenv
```

### 2. Configure Environment

Create a `.env` file:

```env
HOST=192.168.1.100
USER=ubuntu
SSH_KEY=/Users/maxime/.ssh/id_rsa
SSH_PASSPHRASE=
DB_NAME=airbnb
LOCAL_DUMP=/Users/maxime/Downloads/Take home activities/MySQL Dump
```

### 3. Run Deployment

```bash
python Fabric_home_activity.py
```

The script will:
- Install MySQL on remote server
- Create database
- Upload and import SQL dump
- Verify tables

## Prerequisites

**Local:** Python 3.6+, SSH access to remote server

**Remote:** Ubuntu/Debian with sudo privileges

## Troubleshooting

**"Module not found: fabric"**
```bash
pip install fabric python-dotenv
```

**"Connection refused"**
- Verify `.env` settings
- Test SSH: `ssh -i /your/key user@host`

**"Dump file not found"**
- Check LOCAL_DUMP path in `.env`
- Use absolute path

**"Permission denied"**
- Ensure user has sudo privileges on remote server
