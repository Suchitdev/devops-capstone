pipeline {

    agent any

    environment {
        DOCKERHUB_USERNAME = "suchit10"
        IMAGE_NAME = "devops-capstone"
        IMAGE_TAG = "latest"
        CONTAINER_NAME = "devops-capstone"

        KUBECONFIG = "/home/jenkins/.kube/config"
    }

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Verify Docker') {
            steps {
                sh 'docker --version'
                sh 'docker info'
            }
        }

        stage('Verify Kubernetes') {
            steps {
                sh '''
                kubectl version --client
                kubectl get nodes
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                dir('app') {
                    sh '''
                    docker build \
                    -t ${DOCKERHUB_USERNAME}/${IMAGE_NAME}:${IMAGE_TAG} .
                    '''
                }
            }
        }

        stage('Run Test Container') {
            steps {
                sh '''
                docker stop ${CONTAINER_NAME} || true
                docker rm ${CONTAINER_NAME} || true

                docker run -d \
                  --name ${CONTAINER_NAME} \
                  -p 5000:5000 \
                  ${DOCKERHUB_USERNAME}/${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }

        stage('Stop Test Container') {
            steps {
                sh '''
                docker stop ${CONTAINER_NAME} || true
                docker rm ${CONTAINER_NAME} || true
                '''
            }
        }

        stage('Docker Login') {
            steps {
                withCredentials([
                    usernamePassword(
                        credentialsId: 'dockerhub-creds',
                        usernameVariable: 'DOCKER_USER',
                        passwordVariable: 'DOCKER_PASS'
                    )
                ]) {

                    sh '''
                    echo "$DOCKER_PASS" | docker login \
                    -u "$DOCKER_USER" \
                    --password-stdin
                    '''
                }
            }
        }

        stage('Push Docker Image') {
            steps {
                sh '''
                docker push ${DOCKERHUB_USERNAME}/${IMAGE_NAME}:${IMAGE_TAG}
                '''
            }
        }

        stage('Deploy to Kubernetes') {
            steps {

                dir('k8s') {

                    sh '''
                    kubectl apply -f namespace.yaml

                    kubectl apply -f deployment.yaml

                    kubectl apply -f service.yaml

                    kubectl apply -f ingress.yaml
                    '''
                }

            }
        }

        stage('Verify Deployment') {
            steps {

                sh '''
                kubectl get deployments -n devops

                kubectl get pods -n devops

                kubectl get svc -n devops
                '''
            }
        }

    }

    post {

        always {

            sh 'docker logout || true'

        }

        success {

            echo 'CI/CD Pipeline Completed Successfully!'

        }

        failure {

            echo 'Pipeline Failed!'

        }

    }

}