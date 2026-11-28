pipeline{
  agent any
  environment{
    APP_URL= 'http://127.0.0.1.1:5001'
  }
  stages{
    stage('Checkout'){
      steps{
        echo 'Fethcing Project from Github'
        checkout scm
      }
    }
    stage('Install Dependecies'){
      steps{
        bat 'python -m pip install -r requirements.txt'
      }
    }
    stage('Starte Flask Appliaction'){
      steps{
        bat '''
         cd /d "%WORKSPACE%\\Automation\\simulator"
        start "FlaskApp" /B pyhton New_app.py'''
      }
    }

    stage('Execute API test'){
      steps{
        bat '''
         cd /d "%WORKSPACE%\\Automation\\simulator"
        pyhton -m robot test_2.robot'''
      }
      }
  }
      post {
        success {
            echo 'Pipeline executed successfully!'
        }

        failure {
            echo 'Pipeline execution failed!'
        }
    }
}
