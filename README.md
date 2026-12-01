# Contact Management System

A system where users can crate, edit, delete, and search contacts. The system is deployed on Google Cloud Services. The following resources were used.

* Artifact Registry
* Secret Manager 
* Cloud SQL
* Cloud Run
* Cloud Build

## Project Setup 

The following commands show how to autheticate and setup the project in the local directory as well as uploading the Docker image onto the artifact registry. 

```bash 
gcloud auth login
gcloud config set project project-id
gcloud auth configure-docker region-docker.pkg.dev
gcloud builds submit --tag region-docker.pkg.dev/project-id/project-repo/image-name:v1
```

## Environment Variables

The following enviroment variables are requird for the project to run properly. 

| Variable | Description | 
| :--- | :--- | :--- | :--- |
| `INSTANCE_CONNECTION_NAME` | Configuration for the PostgreSQL database in Cloud SQL | 
| `DB_NAME` | The name of the database | 
| `DB_USER` | The owner of the database | 
| `DB_PASSWORD` | The password required to access the database | 
