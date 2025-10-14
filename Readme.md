[Readme.md](https://github.com/user-attachments/files/22634071/Readme.md)
# Python
__pycache__/
*.pyc

# Docker
*.env
*.log
*.pid
*.sock

# Dummy Request Counter

This is a simple multi-container application that counts the number of requests made to the root endpoint.

## How to Run

1. Build and start the containers:
   ```bash
   docker-compose up --build
   ```
## Persistent Storage and Networks

- Redis data is persisted in the `redis-data` volume.
- The `web` and `redis` services communicate over the `app-network` network.
