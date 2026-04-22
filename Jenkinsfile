pipeline {
    agent any
    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/dasarijyothi86/mynewrepo1.git'
            }
        }
        stage('Install Dependencies') {
            steps {
                bat 'pip install -r requirements.txt'
            }
        }
        stage('Generate Tests via Ollama') {
            steps {
                bat 'python scripts/generate_tests.py'
            }
        }
        stage('Run Tests') {
            steps {
                bat 'python -m pytest tests/ -v --json-report --json-report-file=reports/results.json'
            }
        }
        stage('Analyse Failures') {
            steps {
                bat 'python scripts/analyse_failures.py'
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
            echo 'Pipeline complete - check reports/ for results'
        }
        failure {
            echo 'Build failed - check reports/failure_analysis.md'
        }
        success {
            echo 'All stages passed!'
        }
    }
}