# hello_again

A Django project with Docker, optimized for large-scale data processing, caching, and testing. This project demonstrates best practices in performance optimization, API design, and scalable architecture.

## Tools & Technologies Used

- Django- Web framework for Python
- Django REST Framework - For building APIs
- PostgreSQL - Relational database
- Redis - In-memory caching for faster API responses
- Docker & Docker Compose - Containerization and orchestration
- Python - Programming language for backend logic
- Gunicorn - WSGI server for deploying Django applications

## Environment Setup

**Important:** Create your own `.env` file in the project root with the following variables

**Docker guid**:

# Build the image
docker-compose build

# Run migrations and generate data
docker-compose run --rm web python manage.py migrate
docker-compose run --rm web python manage.py data_generator --count 3000000 --batch 20000

# Start the server
docker-compose up -d

# Run tests
docker-compose run --rm test



