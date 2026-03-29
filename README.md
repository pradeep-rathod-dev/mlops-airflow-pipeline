# End-to-End MLOps Airflow Pipeline 🚀

An industry-standard MLOps orchestration pipeline utilizing **Apache Airflow**, **Docker**, **Scikit-Learn**, and **Kubernetes** to automate the machine learning lifecycle from data extraction to deployment.

## 🏗️ Architecture Stack
* **Orchestrator**: Apache Airflow (CeleryExecutor)
* **Message Broker**: Redis
* **Metadata Database**: PostgreSQL 13
* **Machine Learning**: Python 3.10, Scikit-Learn, Pandas
* **Deployment**: Kubernetes (EKS/Minikube)
* **CI/CD**: GitHub Actions

## 📂 Project Structure
```text
mlops-airflow-pipeline/
├── airflow/
│   ├── dags/
│   │   └── ml_training_dag.py       # Core Orchestration Pipeline
│   ├── docker-compose.yaml          # Local Airflow Cluster (Webserver, Scheduler, Worker)
│   ├── Dockerfile                   # Custom build adding ML dependencies to Airflow
│   └── requirements.txt             # Pip packages for DAG logic
├── model/
│   └── train.py                     # Isolated Random Forest scikit-learn logic
├── kubernetes/
│   └── airflow-deployment.yaml      # Sample EKS deployment template
└── .github/
    └── workflows/
        └── ml-pipeline.yaml         # Continuous Integration for Airflow DAGs
```

## 🔄 The Pipeline Workflow
The DAG `ml_training_pipeline` runs weekly and consists of the following isolated tasks:
1. `extract_data`: Pulls the raw dataset from source.
2. `perform_data_quality_checks`: Validates schema and null values.
3. `train_machine_learning_model`: Hands off execution to `train.py` which trains a Random Forest Classifier.
4. `evaluate_and_register_model`: Compares accuracy against a threshold (configured in Airflow Variables, defaults to 0.85). If it passes, it "registers" the model.
5. `trigger_deployment`: If registered, kicks off a webhook to a GitOps repository (like ArgoCD) for live deployment.

## 🏃 Getting Started Locally

1. **Initialize the Airflow Database**:
   ```bash
   cd airflow
   docker compose up airflow-init
   ```
2. **Start the Cluster**:
   ```bash
   docker compose up -d
   ```
3. **Access the UI**:
   Navigate to `http://localhost:8080`. (Default login: `admin` / `admin`).
4. **Run the Pipeline**:
   Unpause the `ml_training_pipeline` DAG in the UI and trigger it manually to watch the MLOps process execute in real time!

## 🛡️ Continuous Integration
Every push to `main` triggers our GitHub Actions pipeline which:
- Lints all Python scripts (`flake8`).
- Runs `airflow.models.DagBag` parser to ensure no DAG importing errors reach production.
- Builds a fresh Docker image of the Airflow environment with the latest ML libraries.

---
*Built to showcase professional-level MLOps engineering capability.*