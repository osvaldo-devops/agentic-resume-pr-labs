pipeline {
    agent any

    environment {
        // Sanitiza o nome da branch: remove caracteres especiais e converte para minúsculas
        // Exemplo: 'feature/login-api' vira 'feature_login_api'
        BRANCH_SAFE  = "${env.BRANCH_NAME.replaceAll(/[^a-zA-Z0-9]/, '_').toLowerCase()}"

        PROJECT_NAME = "odoo_stg_${BRANCH_SAFE}"
        IMAGE_NAME   = "odoo_img:${BRANCH_SAFE}"

        // Gera uma porta dinâmica entre 9000 e 9999 baseada no nome da branch
        PORT         = "${9000 + (BRANCH_SAFE.hashCode().abs() % 1000)}"
    }

    stages {
        stage('🔍 Info Staging') {
            steps {
                script {
                    echo "🛠️ Criando ambiente de staging para a branch: ${env.BRANCH_NAME}"
                    echo "📦 Container Project: ${PROJECT_NAME}"
                    echo "🌐 Porta Alocada: ${PORT}"
                }
            }
        }

        stage('🏗️ Build Staging Image') {
            steps {
                echo "Construindo imagem Docker..."
                sh "docker build --no-cache -t ${IMAGE_NAME} -f docker/Dockerfile ."
            }
        }

        stage('🚢 Deploy Staging App') {
            steps {
                script {
                    echo "Limpando ambiente anterior (se existir)..."
                    sh "docker compose -p ${PROJECT_NAME} -f docker/docker-compose.yml down --remove-orphans"

                    echo "Subindo novo ambiente na porta ${PORT}..."
                    sh """
                    IMAGE_NAME=${IMAGE_NAME} PORT=${PORT} \
                    docker compose -p ${PROJECT_NAME} -f docker/docker-compose.yml up -d
                    """

                    echo "⏳ Aguardando 20s para o Odoo iniciar..."
                    sleep 20

                    echo "🧪 Criando Banco de Dados da Branch..."
                    sh """
                    docker exec ${PROJECT_NAME}-odoo-1 \
                    odoo -d db_${BRANCH_SAFE} -i base --stop-after-init
                    """
                }
            }
        }
    }

    post {
        success {
            script {
                echo "✅ AMBIENTE DE STAGING PRONTO!"
                echo "🔗 Acesse em: http://seu-ip-local:${PORT}"
                echo "🗄️ Banco de dados: db_${BRANCH_SAFE}"
            }
        }
        failure {
            echo "❌ Falha no deploy da branch ${env.BRANCH_NAME}. Verifique se a porta ${PORT} já está em uso ou se há erros no Dockerfile."
        }
    }
}