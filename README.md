# Full-Stack Interview Challenge

Welcome to the Full-Stack Interview Challenge. This repository contains a task management application with a FastAPI backend and a React frontend.

## Quick Start

### Prerequisites
- Docker and Docker Compose installed.

### Setup
1. Build and start the services:
   ```bash
   docker-compose up --build
   ```
2. Access the application:
   - Frontend: [http://localhost:3000](http://localhost:3000)
   - API Documentation: [http://localhost:8000/docs](http://localhost:8000/docs)

### Running Tests
- Backend tests: `docker-compose exec api pytest`
- Frontend tests: `docker-compose exec web npm test`

For more detailed instructions, please refer to the [Candidate Guide](docs/candidate_guide.md).
