import json
import os
import subprocess
import tempfile
from pathlib import Path

email = os.environ['PGADMIN_DEFAULT_EMAIL']
database = os.environ['POSTGRES_DB']
username = os.environ['POSTGRES_USER']
password = os.environ['POSTGRES_PASSWORD']
storage = Path('/var/lib/pgadmin/storage') / email.replace('@', '_')
storage.mkdir(parents=True, exist_ok=True)
passfile = storage / '.pgpass-compose'


def escape(value):
    return value.replace('\\', '\\\\').replace(':', '\\:')


with open(passfile, 'w', opener=lambda path, flags: os.open(path, flags, 0o600)) as file:
    os.chmod(passfile, 0o600)
    file.write(':'.join(map(escape, ['postgres', '5432', '*', username, password])) + '\n')

server = {
    'Name': 'PostgreSQL (Docker Compose)',
    'Group': 'Servers',
    'Host': 'postgres',
    'Port': 5432,
    'MaintenanceDB': database,
    'Username': username,
    'ConnectionParameters': {'sslmode': 'prefer', 'passfile': '.pgpass-compose'},
}
with tempfile.TemporaryDirectory(prefix='pgadmin-compose-') as directory:
    config = Path(directory) / 'servers.json'
    config.write_text(json.dumps({'Servers': {'1': server}}))
    os.environ['PGADMIN_SERVER_JSON_FILE'] = str(config)
    if Path('/var/lib/pgadmin/pgadmin4.db').exists():
        exported = Path(directory) / 'existing.json'
        command = ['/venv/bin/python3', '/pgadmin4/setup.py']
        subprocess.run(command + ['dump-servers', str(exported), '--user', email], check=True)
        existing = json.loads(exported.read_text()).get('Servers', {})
        if not any(item.get('Host') == 'postgres' and item.get('MaintenanceDB') == database and item.get('Username') == username for item in existing.values()):
            subprocess.run(command + ['load-servers', str(config), '--user', email], check=True)
    # Preserve the generated file while the official entrypoint initializes pgAdmin.
    os.execv('/entrypoint.sh', ['/entrypoint.sh'])
