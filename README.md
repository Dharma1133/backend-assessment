# Dockerized Data Pipeline

This project is a dockerized multi-service data pipeline designed to simulate fetching data from an external mock API, processing the data, and reliably ingesting it into a PostgreSQL database.

## Architecture & Services

The architecture relies on Docker Compose to orchestrate three independent services:

1. **Mock Server (Flask) - Port 5000**
   - Serves as the simulated external data source.
   - Provides paginated mock customer data via REST endpoints.
2. **Pipeline Service (FastAPI) - Port 8000**
   - Responsible for ingesting data from the Mock Server.
   - Inserts and updates (upserts) customer data into the database.
   - Provides an API boundary to interact with the finalized stored data.
3. **Database (PostgreSQL 15) - Port 5432**
   - The primary data store for the pipeline.
   - Stores the fully ingested customer data records persistently.

## Prerequisites

Before running this project, ensure you have the following installed:
- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/)

## How to Run

1. Clone or navigate to the project root directory where `docker-compose.yml` resides.
2. Build and start the services using Docker Compose:

   ```bash
   docker-compose up --build
   ```

3. The services will initialize. The PostgreSQL database must be ready before the application services fully stand up. Wait until the console logs confirm the APIs are running.

## API Endpoints

### Pipeline Service (FastAPI) - `http://localhost:8000`

- **POST `/api/ingest`**
  - Triggers the data ingestion pipeline. It fetches paginated data from the Mock Server and incrementally syncs it into the PostgreSQL database. Returns the total number of records successfully processed.
- **GET `/api/customers?page=1&limit=10`**
  - Fetches the stored customer records directly from PostgreSQL, with built-in pagination limits.
- **GET `/api/customers/{customer_id}`**
  - Retrieves a specific, stored customer record by their unique ID.

> **Note**: FastAPI provides automatic interactive documentation available at `http://localhost:8000/docs`.

### Mock Server (Flask) - `http://localhost:5000`

- **GET `/api/health`**
  - Simple health check returning `{"status": "ok"}`.
- **GET `/api/customers?page=1&limit=10`**
  - Provides the simulated mock customer payload, formatted with pagination.
- **GET `/api/customers/{customer_id}`**
  - Retrieves a specific simulated customer record belonging to the given ID.

## Database Access

If you need to connect to the configured PostgreSQL database directly (e.g., via DBeaver or PgAdmin):

- **Host**: `localhost`
- **Port**: `5432`
- **Username**: `postgres`
- **Password**: `1234`
- **Database**: `customer_db`
