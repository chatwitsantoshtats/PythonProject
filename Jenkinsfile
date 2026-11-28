pipline{
  agent any
  environment{
    APP_URL= 'http://127.0.0.1.1:5001'
  }
  stages{
    stage('Checkout'){
      steps{
        echo 'Fethcing Project from Github'
        checkoput scm
      }
    }
    stage('Install Dependecies'){
      steps{
        bat 'python -m pip intall -r requirments.txt'
      }
    }
    stage('Starte Flask Appliaction'){
      steps{
        bat '''start "FlaskApp" /B pyhton New_app.py'''
      }
    }

    stage('Execute API test'){
      steps{
        bat '''pyhton -m robot test_2.robot'''
      }
      }
  }
}
