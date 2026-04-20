FROM postgres:16

# Install pgvector
RUN apt-get update && \
    apt-get install -y postgresql-16-pgvector

# Set environment variables
ENV POSTGRES_DB=rag_db
ENV POSTGRES_USER=postgres
ENV POSTGRES_PASSWORD=postgres

# Expose PostgreSQL port
EXPOSE 5432