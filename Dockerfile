# Stage 1: Build stage
FROM python:3.14 AS build

WORKDIR /app

# Create virtual environment
RUN python -m venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

# Install dependencies
COPY flask_app/requirements.txt /app/

RUN pip install --no-cache-dir -r requirements.txt

# Copy application and model files
COPY flask_app/ /app/
COPY models/vectorizer.pkl /app/models/vectorizer.pkl

# Download NLTK data
RUN python -m nltk.downloader -d /opt/nltk_data stopwords wordnet


# Stage 2: Final stage
FROM python:3.14-slim AS final

WORKDIR /app

ENV PATH="/opt/venv/bin:$PATH" \
    NLTK_DATA="/opt/nltk_data"

# Copy only required resources
COPY --from=build /opt/venv /opt/venv
COPY --from=build /opt/nltk_data /opt/nltk_data
COPY --from=build /app /app

# Verify Gunicorn installation
RUN gunicorn --version

EXPOSE 5000

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--timeout", "120", "app:app"]
