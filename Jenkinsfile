pipeline {
    agent any

    environment {
        DOCKER_IMAGE = "bsan17/payments-service"
        TAG = "${BUILD_NUMBER}"
    }

    stages {

        stage('Clone') {
            steps {
                git 'https://github.com/bsangram17-design/finpaydevops.git'
            }
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t $DOCKER_IMAGE:$TAG payments-service/'
            }
        }

        stage('Docker Login') {
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhubcred',
                usernameVariable: 'USER', passwordVariable: 'PASS')]) {
                    sh 'echo $PASS | docker login -u $USER --password-stdin'
                }
            }
        }

        stage('Push Image') {
            steps {
                sh 'docker push $DOCKER_IMAGE:$TAG'
            }
        }

        stage('Deploy Green') {
            steps {
                sh '''
                sed -i "s|IMAGE_PLACEHOLDER|$DOCKER_IMAGE:$TAG|g" k8s/payments-green.yaml
                kubectl apply -f k8s/payments-green.yaml
                '''
            }
        }

        stage('Wait for Pods') {
            steps {
                sh 'kubectl rollout status deployment/payments-green --timeout=120s'
            }
        }

        stage('Switch Traffic') {
            steps {
                sh '''
                kubectl patch svc payments-service \
                -p '{"spec":{"selector":{"app":"payments","version":"green"}}}'
                '''
            }
        }
    }
}
