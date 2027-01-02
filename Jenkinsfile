pipeline {
    agent any

    environment {
        COMPOSE_PROJECT_NAME = 'microservice-for-devops'
    }

    stages {
        stage('Build') {
            steps {
                sh 'docker compose build'
            }
        }
    }
}