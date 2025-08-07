# LogTrack - Logistics Tracking System

LogTrack is a logistics tracking system designed to reduce delivery delays and improve customer satisfaction. This project utilizes Python, Django, PostgreSQL, and Docker to create a robust and scalable application.

## Features

- **Delivery Tracking**: Monitor the status of deliveries in real-time.
- **Predictive Analytics**: Utilize data-driven models to optimize route planning and resource allocation.
- **User-Friendly Interface**: Easy-to-navigate web interface for both customers and administrators.

## Technologies Used

- Python
- Django
- PostgreSQL
- Docker

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/yourusername/logtrack.git
   cd logtrack
   ```

2. Create a virtual environment and activate it:
   ```
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

3. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

4. Set up the database:
   - Create a PostgreSQL database and update the `.env` file with your database credentials.

5. Run migrations:
   ```
   python manage.py migrate
   ```

6. Start the development server:
   ```
   python manage.py runserver
   ```

## Usage

- Access the application at `http://127.0.0.1:8000/`.
- Use the admin interface to manage deliveries and track logistics.

## Docker Setup

To run the application using Docker, follow these steps:

1. Build the Docker image:
   ```
   docker-compose build
   ```

2. Start the services:
   ```
   docker-compose up
   ```

3. Access the application at `http://localhost:8000/`.

## Contributing

Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.