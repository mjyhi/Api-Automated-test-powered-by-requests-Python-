pipeline {
    agent any

    environment {
        PYTHONUNBUFFERED = '1'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup') {
            steps {
                sh '''#!/usr/bin/env bash
                set -e
                python -m venv .venv
                . .venv/bin/activate
                pip install --upgrade pip
                pip install -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''#!/usr/bin/env bash
                set -e
                . .venv/bin/activate
                mkdir -p reports logs reports/allure-results
                pytest -ra --alluredir=reports/allure-results --junitxml=reports/junit.xml --html=reports/report.html --self-contained-html
                if command -v allure >/dev/null 2>&1; then
                  allure generate reports/allure-results -o reports/allure-report --clean
                fi
                '''
            }
        }
    }

    post {
        always {
            junit 'reports/junit.xml'
            archiveArtifacts artifacts: 'reports/**, logs/**', fingerprint: true
        }
    }
}
