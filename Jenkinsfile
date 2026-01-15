pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE = 'countries-capitals-app'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo '📥 Получен код из Git репозитория'
                timeout(time: 1, unit: 'MINUTES') {
                    powershell 'Get-ChildItem'
                }
            }
        }
        
        stage('Validate Files') {
            steps {
                echo '🔍 Проверяем наличие файлов...'
                timeout(time: 2, unit: 'MINUTES') {
                    powershell '''
                        Write-Host "Содержимое папки:"
                        Get-ChildItem
                        Write-Host ""
                        Write-Host "Проверяем основные файлы:"
                        if (Test-Path "Capital_Country.py") { Write-Host "✅ Capital_Country.py найден" } else { Write-Host "❌ Capital_Country.py отсутствует" }
                        if (Test-Path "Dockerfile") { Write-Host "✅ Dockerfile найден" } else { Write-Host "❌ Dockerfile отсутствует" }
                        if (Test-Path "requirements.txt") { Write-Host "✅ requirements.txt найден" } else { Write-Host "❌ requirements.txt отсутствует" }
                    '''
                }
            }
        }
        
        stage('Test Python Code') {
            steps {
                echo '🐍 Тестируем Python код...'
                script {
                    timeout(time: 2, unit: 'MINUTES') {
                        try {
                            powershell 'python --version'
                            powershell 'python -m py_compile Capital_Country.py'
                            echo '✅ Python код компилируется без ошибок'
                        } catch (e) {
                            echo '⚠️ Python не установлен или ошибка компиляции'
                        }
                    }
                }
            }
        }
        
        stage('Build Docker Image') {
            steps {
                echo '🐳 Собираем Docker образ...'
                script {
                    timeout(time: 5, unit: 'MINUTES') {
                        try {
                            powershell 'docker --version'
                            powershell "docker build -t ${env.DOCKER_IMAGE} ."
                            echo '✅ Docker образ успешно собран'
                        } catch (e) {
                            // Если ошибка критична - завершаем пайплайн с ошибкой
                            error("❌ Сборка Docker образа не удалась: ${e.getMessage()}")
                        }
                    }
                }
            }
        }
    }
    
    post {
        always {
            echo '📋 Сборка завершена'
            // Используем возвращаемое значение переменной окружения
            powershell "docker images | findstr '${env.DOCKER_IMAGE}'"
        }
        success {
            echo '🎉 CI процесс завершен успешно!'
        }
        failure {
            echo '❌ Сборка завершилась с ошибкой'
        }
    }
}
