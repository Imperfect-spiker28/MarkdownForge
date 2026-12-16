pipeline {
  agent any
  stages {
    stage('MarkdownForge') {
      steps { sh 'pip install -e . pytest && pytest -q' }
    }
  }
}
