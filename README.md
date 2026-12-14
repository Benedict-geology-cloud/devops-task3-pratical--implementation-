# Task 3 - Practical Implementation Project
Task Manager API built with Flask, Docker, Postgres, CI/CD.

Architecture: User -> Flask API (Docker) -> Postgres DB
CI/CD: Push -> GitHub Actions -> pytest -> Docker Build -> Deploy to EC2

Run locally:
docker-compose up
Test: http://localhost:5000/tasks
Health: http://localhost:5000/health
