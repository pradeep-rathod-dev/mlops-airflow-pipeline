FROM apache/airflow:2.7.1-python3.10

USER root

# Install system dependencies required for ML packages
RUN apt-get update \
  && apt-get install -y --no-install-recommends \
         build-essential \
         libgomp1 \
  && apt-get autoremove -yqq --purge \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*

USER airflow

# Install ML requirements
COPY requirements.txt /requirements.txt
RUN pip install --no-cache-dir -r /requirements.txt
