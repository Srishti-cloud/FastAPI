# Use the official Python image from the Docker Hub
FROM python:3.9-slim


ENV MYSQL_USER=user \
    MYSQL_PASSWORD=password123 \
    MYSQL_HOST=localhost \
    MYSQL_PORT=3306 



# Set the working directory in the container

WORKDIR /ToDoApp

# Copy the requirements file into the container
COPY requirements.txt /ToDoApp/

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code into the container
COPY . /ToDoApp 

# Expose the port the app runs on
EXPOSE 8000

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]