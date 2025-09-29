# Todo FastAPI Project

A modern FastAPI application with PostgreSQL, Docker, and async database operations.


## 📁 Project Structure
```
todo/
├── .devcontainer/          # VS Code Dev Container configuration
│   └── devcontainer.json   # Development environment setup
├── .env                    # Environment variables (create from example.env)
├── backend/                # FastAPI application
│   ├── Dockerfile          # Production Docker image
│   ├── requirements.txt    # Python dependencies
│   └── src/               # Application source code
│       ├── __init__.py
│       ├── main.py        # FastAPI application entry point
│       ├── config.py      # Configuration management
│       └── database.py    # Database connection setup
├── docker-compose.yaml     # Multi-container setup
└── README.md              # This file
```

## 🚀 Quick Start
### Prerequisites
- Docker and Docker Compose
- VS Code (recommended) with Dev Containers extension


## Initial Setup

1. Clone and navigate to the project:

    ```bash
    cd todo
    ```


2. Set up environment variables:

    ```bash
    cp example.env .env
    # Edit .env with your database credentials
    ```

3. Build and start the application:
    ```bash
    docker compose up --build
    ```

4. Access the application:

- API: http://localhost:8000

- API Documentation: http://localhost:8000/docs

- Health Check: http://localhost:8000/health


## 🛠 Development
### Running from Command Line

#### Start the full stack:
```bash 
docker compose up --build
```

#### Start in detached mode:
```bash 
docker compose up -d
```

#### View logs:
```bash
docker compose logs -f api
```

#### Stop the application:
```bash
docker compose down
```

#### Stop and remove volumes:
```bash
docker compose down -v
```

## Running from VS Code (Recommended)
1. **Open the project in VS Code**

2. **Install the Dev Containers extension**

3. **Reopen in Container:**

- Press Ctrl+Shift+P (Windows/Linux) or Cmd+Shift+P (Mac)

- Select "Dev Containers: Reopen in Container"

4. **VS Code will:**

- Build and start the containers

- Install Python extensions

- Set up the development environment

- Forward ports 8000 (FastAPI) and 5432 (PostgreSQL)

5. **Start the development server:**

- Open a terminal in VS Code (`Ctrl+``)

- Run: uvicorn src.main:app --host 0.0.0.0 --port 8000 --reload


## Code Quality Tools
The project uses **Ruff** for formatting, linting, and import sorting:

**Automatic on save:**

Import sorting and code formatting happen automatically when you save Python files


**Manual commands:**
```bash
# Format code
ruff format src/

# Check for issues
ruff check src/

# Fix issues automatically
ruff check --fix src/

# Run both format and fix
ruff check --fix src/ && ruff format src/
```


## 📊 Database Management with Alembic
### Creating New Models
1. Define your model in `src/models.py`:

```python
from sqlalchemy import Column, Integer, String, DateTime
from .database import Base
from datetime import datetime

class TodoItem(Base):
    __tablename__ = "todo_items"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    description = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
```

2. **Import the model in** src/main.py to ensure Alembic detects it

### Generating Migrations
1. **Create a migration:**
```bash
docker compose exec api alembic revision --autogenerate -m "Add todo_items table"
```
2. **Apply the migration:**
```bash
docker compose exec api alembic upgrade head
```

### Common Alembic Commands
```bash
# Create a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply all pending migrations
alembic upgrade head

# Apply specific migration
alembic upgrade <migration_id>

# Rollback one migration
alembic downgrade -1

# Rollback to specific migration
alembic downgrade <migration_id>

# Check current migration state
alembic current

# Show migration history
alembic history --verbose
```

## 🔧 Configuration Files
- `.devcontainer/devcontainer.json`: VS Code development environment

- `docker-compose.yaml`: Multi-container orchestration

- `backend/Dockerfile`: Application container definition

- `backend/requirements.txt`: Python dependencies

- `backend/src/config.py`: Application configuration

- `alembic.ini`: Database migration configuration (when added)


## 🔄 Maintenance
### Updating Dependencies
1. **Edit** backend/requirements.txt
2. **Rebuild the container:**
```bash
docker compose build --no-cache api
docker compose up
```

### Rebuilding After Changes
**Full rebuild:**
```bash
docker compose down
docker compose build --no-cache
docker compose up
```

**Rebuild specific service:**
```bash
docker compose build api
docker compose up
```

### Database Backups
```bash
# Backup database
docker compose exec postgres pg_dump -U postgres todo_db > backup.sql

# Restore database
docker compose exec -T postgres psql -U postgres todo_db < backup.sql
```

## 🐛 Troubleshooting
#### Common Issues
**Port already in use:**
```bash
# Find and kill process using port
sudo lsof -i :8000
kill -9 <PID>
```

**Database connection errors:**

- Check if PostgreSQL container is running: `docker compose ps`

- Verify credentials in `.env` file

- Ensure database URL matches credentials

**Migration issues:**

- Check if models are imported in application code

- Verify Alembic configuration in `alembic.ini`

## Getting Help
1. Check container logs: `docker compose logs api`

2. Check database logs: `docker compose logs postgres`

3. Ensure all environment variables are set correctly

4. Verify Docker and Docker Compose versions



