pipeline{
  agent any
  environment{
    APP_URL= 'http://127.0.0.1.1:5001'
  }
  stages{
    stage('Checkout'){
      steps{
        echo 'Fetching Project from Github'
        checkout scm
      }
    }
    stage('Install Dependecies'){
      steps{
        bat 'python -m pip install -r requirements.txt'
      }
    }
    stage('Start Flask Appliaction'){
      steps{
        bat '''
          cd /d "%WORKSPACE%\\Automation\\simulator"
        start "FlaskApp" /B python New_app.py
        '''
      }
    }

    stage('Execute API test'){
      steps{
        bat '''
        
         cd /d "%WORKSPACE%\\Robot_API_Project\\testsr"
        python -m robot test_2.robot'''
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
