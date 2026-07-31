pipeline {

    agent any

    environment {

        AWS_REGION = "ap-south-1"
        AWS_ACCOUNT_ID = "657577038329"
        ECR_REPOSITORY = "devops-capstone"

        IMAGE_TAG = "latest"
        CONTAINER_NAME = "devops-capstone"

        KUBECONFIG = "/var/jenkins_home/.kube/config"
        AWS_PAGER = ""

    }

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
            }
        }

        stage('Verify Docker') {
            steps {
                sh '''
                docker --version
                docker info
                '''
            }
        }

        stage('Verify Kubernetes') {
            steps {
                sh '''
                kubectl version --client
                kubectl --kubeconfig=$KUBECONFIG get nodes
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                dir('app') {
                    sh '''
                    docker build \
                    -t ${ECR_REPOSITORY}:${IMAGE_TAG} .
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
                  ${ECR_REPOSITORY}:${IMAGE_TAG}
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

        stage('Login to Amazon ECR') {
            steps {
                sh '''
                aws ecr get-login-password \
                  --region ${AWS_REGION} | docker login \
                  --username AWS \
                  --password-stdin \
                  ${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com
                '''
            }
        }

        stage('Tag Docker Image') {
            steps {
                sh '''
                docker tag \
                ${ECR_REPOSITORY}:${IMAGE_TAG} \
                ${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/${ECR_REPOSITORY}:${IMAGE_TAG}
                '''
            }
        }

        stage('Push Docker Image') {
            steps {
                sh '''
                docker push \
                ${AWS_ACCOUNT_ID}.dkr.ecr.${AWS_REGION}.amazonaws.com/${ECR_REPOSITORY}:${IMAGE_TAG}
                '''
            }
        }

        stage('Deploy to Amazon EKS') {
            steps {
                dir('k8s') {
                    sh '''
                    kubectl --kubeconfig=$KUBECONFIG apply -f namespace.yaml
                    kubectl --kubeconfig=$KUBECONFIG apply -f deployment.yaml
                    kubectl --kubeconfig=$KUBECONFIG apply -f service.yaml
                    kubectl --kubeconfig=$KUBECONFIG apply -f ingress.yaml

                    kubectl --kubeconfig=$KUBECONFIG rollout restart deployment/devops-capstone -n devops

                    kubectl --kubeconfig=$KUBECONFIG rollout status deployment/devops-capstone -n devops
                    '''
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                sh '''
                kubectl --kubeconfig=$KUBECONFIG get deployments -n devops
                kubectl --kubeconfig=$KUBECONFIG get pods -n devops
                kubectl --kubeconfig=$KUBECONFIG get svc -n devops
                kubectl --kubeconfig=$KUBECONFIG get ingress -n devops
                '''
            }
        }

    }

    post {

        always {
            sh 'docker logout || true'
        }

        success {
            echo '========================================='
            echo 'Production CI/CD Pipeline Successful!'
            echo 'Docker Image Built'
            echo 'Image Pushed to Amazon ECR'
            echo 'Deployment Restarted'
            echo 'Application Deployed to Amazon EKS'
            echo '========================================='
        }

        failure {
            echo '========================================='
            echo 'Production CI/CD Pipeline Failed!'
            echo '========================================='
        }

    }

}