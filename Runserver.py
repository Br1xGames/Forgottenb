pip install python-aternos

from aternosapi import AternosAPI

# Log in to your account
# Note: Using your ATERNOS_SESSION cookie is highly recommended over plain passwords to avoid trigger-blocking
aternos = AternosAPI("Jaklesuxx", "mcserver")

# Get your server list and select the first one
servers = aternos.list_servers()
my_server = servers[0]

# Start the server
my_server.start()
print("Server start request sent successfully!")
