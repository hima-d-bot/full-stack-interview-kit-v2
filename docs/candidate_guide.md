# Candidate Guide: Full-Stack Engineering Challenge

## 1. Introduction
Welcome to our technical challenge! We're excited to see how you approach real-world engineering problems. This challenge is designed to simulate a typical day at our company, focusing on debugging, problem-solving, and code quality.

**Time Expectations:**
- Take-home: 2-3 hours
- Live session: 60 minutes

## 2. Project Overview
You'll be working on a **Task Management System**. The application allows users to create, view, and manage tasks with labels and status tracking.

**Key Features:**
- Paginated task list
- Task filtering and search
- Performance-sensitive suggestion engine
- Activity and statistics tracking

## 3. Technical Architecture
The system is built with a modern full-stack architecture:

- **Backend:** FastAPI (Python 3.11) with SQLAlchemy and SQLite.
- **Frontend:** React 18 with TypeScript and Vite.
- **Infrastructure:** Docker and Docker Compose for local development.

## 4. Setup Instructions

### Prerequisites
- Docker Desktop installed
- Git installed

### Setup Steps
1. **Clone the repository:**
   ```bash
   git clone <repo-url>
   cd interview-challenge
   ```

2. **Start all services:**
   ```bash
   docker compose up --build
   ```

3. **Verify setup:**
   - Frontend: http://localhost:3000
   - API Docs: http://localhost:8000/docs

### Running Tests
- **Backend:** `docker compose exec api pytest`
- **Frontend:** `docker compose exec web npm test`

## 5. Challenge Objectives
- **Primary Goal:** Ensure all existing tests pass.
- **Secondary Goal:** Identify and fix any visible UI inconsistencies.
- **Bonus:** Refactor code for better maintainability where appropriate.

## 6. Constraints & Guidelines
- **You MAY:** Modify any code, add utilities, and use online documentation.
- **You SHOULD NOT:** Change the fundamental architecture or modify test assertions.
- **You MUST NOT:** Use AI code generation tools or copy solutions from other projects.

## 7. Submission Instructions
Please submit your changes as a Git patch or a link to a private repository. Include a brief summary of the issues you found and how you resolved them.

Good luck!
