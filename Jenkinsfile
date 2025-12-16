pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'Pulling repository'
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                echo 'Building application image'
                sh 'docker build -t task-api .'
            }
        }

        stage('Run Tests in Docker Compose') {
            steps {
                echo 'Executing pytest in isolated test container'
                sh 'docker compose up --build --abort-on-container-exit || true'
            }
        }

        stage('Analyse Test Results') {
            steps {
                script {
                    def logs = sh(script: "docker logs task-api-tests", returnStdout: true)
                    echo logs

                    if (!logs.contains("passed")) {
                        error "Tests failed in Docker container"
                    }
                }
            }
        }

        stage('Deploy Container') {
            steps {
                echo 'Running the application container'
                sh 'docker run -d -p 5000:5000 --name task-api-container task-api'
            }
        }
    }

    post {
        always {
            echo 'Cleaning up containers'
            sh 'docker rm -f task-api-container || true'
            sh 'docker compose down || true'
        }
    }
}
