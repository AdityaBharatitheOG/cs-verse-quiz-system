# Quiz System - Docker Setup

This guide will help you run the Quiz System using Docker containers.

## Prerequisites

### Install Docker on macOS

1. **Install Homebrew** (if not already installed):
   ```bash
   /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
   ```

2. **Install Docker Desktop**:
   ```bash
   brew install --cask docker
   ```

3. **Start Docker Desktop**:
   - Open Docker Desktop from Applications
   - Wait for Docker to start (you'll see the Docker icon in the menu bar)

4. **Verify Installation**:
   ```bash
   docker --version
   docker-compose --version
   ```

## Quick Start

### Development Mode

1. **Navigate to the project directory**:
   ```bash
   cd quiz_system
   ```

2. **Build and run the containers**:
   ```bash
   docker-compose up --build
   ```

3. **Access the application**:
   - Frontend: http://localhost
   - Backend API: http://localhost:5002

### Production Mode

1. **Build and run production containers**:
   ```bash
   docker-compose -f docker-compose.prod.yml up --build -d
   ```

2. **Access the application**:
   - Frontend: http://localhost
   - Backend API: http://localhost:5002

## Docker Commands

### Basic Operations

```bash
# Build and start containers
docker-compose up --build

# Start containers in background
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs

# View logs for specific service
docker-compose logs backend
docker-compose logs frontend

# Restart a service
docker-compose restart backend
```

### Development Commands

```bash
# Rebuild a specific service
docker-compose build backend

# Run commands in container
docker-compose exec backend python -c "print('Hello from backend')"

# Access container shell
docker-compose exec backend bash
docker-compose exec frontend sh
```

### Cleanup Commands

```bash
# Remove containers and networks
docker-compose down

# Remove containers, networks, and volumes
docker-compose down -v

# Remove all unused containers, networks, images
docker system prune

# Remove all unused containers, networks, images, and volumes
docker system prune -a --volumes
```

## Container Details

### Backend Container
- **Base Image**: Python 3.11 slim
- **Port**: 5002
- **Database**: SQLite (stored in Docker volume)
- **Production**: Uses Gunicorn WSGI server

### Frontend Container
- **Base Image**: Node 18 Alpine (build) + Nginx Alpine (runtime)
- **Port**: 80
- **Build**: Multi-stage build for optimized production image
- **Proxy**: Nginx proxies API calls to backend

## Volumes

- `quiz_data`: Persistent storage for SQLite database

## Networks

- `quiz-network`: Bridge network for container communication

## Environment Variables

### Backend
- `FLASK_ENV`: Set to 'production' in production mode
- `FLASK_DEBUG`: Set to 0 in production mode

## Troubleshooting

### Common Issues

1. **Port already in use**:
   ```bash
   # Find process using port 80 or 5002
   lsof -ti:80 | xargs kill -9
   lsof -ti:5002 | xargs kill -9
   ```

2. **Docker daemon not running**:
   - Start Docker Desktop application
   - Wait for Docker to fully start

3. **Permission denied**:
   ```bash
   # Make sure Docker Desktop is running
   # Try running with sudo (not recommended for regular use)
   sudo docker-compose up
   ```

4. **Container won't start**:
   ```bash
   # Check logs
   docker-compose logs backend
   
   # Rebuild containers
   docker-compose down
   docker-compose up --build
   ```

5. **Database issues**:
   ```bash
   # Remove volume and recreate
   docker-compose down -v
   docker-compose up --build
   ```

## Health Checks

Both containers include health checks:
- Backend: Checks if API endpoint responds
- Monitoring: `docker-compose ps` shows health status

## Security Notes

- Production containers run with non-root users
- Nginx serves static files efficiently
- Database is isolated within Docker network
- No sensitive data in environment variables (use Docker secrets for production)

## Performance

- Frontend uses multi-stage build for smaller image size
- Backend uses Gunicorn with multiple workers in production
- Nginx handles static file serving and API proxying
- Docker volumes provide persistent data storage