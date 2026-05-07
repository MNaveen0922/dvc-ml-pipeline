# DVC ML Pipeline Project

## Technologies Used
- Git
- DVC
- AWS S3
- Python

## Project Structure
- data/
- model/
- src/
- dvc.yaml
- dvc.lock

## Pipeline Stages
1. Data Preprocessing
2. Model Training
3. Model Evaluation

## Commands

### Run Pipeline
py -m dvc repro

### Track Dataset
py -m dvc add data/data.csv

### Push Data to Remote Storage
py -m dvc push

### Pull Data from Remote Storage
py -m dvc pull