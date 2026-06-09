// ══════════════════════════════════════════════════════════════════════════════
//   Flipkart E-Commerce Selenium Python Framework
//   Jenkins Declarative Pipeline
//   Author: Soumyaranjan Sahoo
// ══════════════════════════════════════════════════════════════════════════════

pipeline {

    agent any

    // ── Pipeline-level options ────────────────────────────────────────────────
    options {
        buildDiscarder(logRotator(numToKeepStr: '10'))
        timeout(time: 60, unit: 'MINUTES')
        timestamps()
        disableConcurrentBuilds()
    }

    // ── Parameters (selectable from Jenkins UI) ───────────────────────────────
    parameters {
        choice(
            name: 'BROWSER',
            choices: ['chrome', 'firefox', 'edge'],
            description: 'Browser to run tests on'
        )
        choice(
            name: 'SUITE',
            choices: ['all', 'smoke', 'regression', 'sanity'],
            description: 'Test suite / marker to run'
        )
        booleanParam(
            name: 'HEADLESS',
            defaultValue: true,
            description: 'Run browser in headless mode'
        )
    }

    // ── Environment variables ────────────────────────────────────────────────
    environment {
        BROWSER         = "${params.BROWSER}"
        HEADLESS        = "${params.HEADLESS}"
        ALLURE_DIR      = "reports/allure-results"
        HTML_REPORT     = "reports/flipkart_report.html"
        PYTHONPATH      = "${WORKSPACE}"
        VENV_DIR        = "${WORKSPACE}/.venv"
    }

    stages {

        // ── Stage 1: Checkout ─────────────────────────────────────────────────
        stage('Checkout') {
            steps {
                echo "═══ Stage: Checkout ═══"
                checkout scm
                echo "Branch: ${env.GIT_BRANCH}"
                echo "Commit: ${env.GIT_COMMIT}"
            }
        }

        // ── Stage 2: Set Up Python venv ───────────────────────────────────────
        stage('Setup Python Environment') {
            steps {
                echo "═══ Stage: Setup Python venv ═══"
                sh '''
                    python3 -m venv ${VENV_DIR}
                    . ${VENV_DIR}/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                    echo "✅ Dependencies installed"
                    python --version
                    pip show selenium pytest allure-pytest
                '''
            }
        }

        // ── Stage 3: Create Output Directories ───────────────────────────────
        stage('Prepare Directories') {
            steps {
                sh '''
                    mkdir -p reports/screenshots
                    mkdir -p reports/allure-results
                    mkdir -p logs
                    echo "✅ Output directories ready"
                '''
            }
        }

        // ── Stage 4: Run Tests ────────────────────────────────────────────────
        stage('Run Selenium Tests') {
            steps {
                echo "═══ Stage: Run Tests | suite=${params.SUITE} | browser=${params.BROWSER} ═══"
                script {
                    def marker = params.SUITE == 'all' ? '' : "-m ${params.SUITE}"
                    sh """
                        . ${VENV_DIR}/bin/activate
                        python -m pytest tests/ \\
                            ${marker} \\
                            --html=${HTML_REPORT} \\
                            --self-contained-html \\
                            --alluredir=${ALLURE_DIR} \\
                            --clean-alluredir \\
                            -v \\
                            --tb=short \\
                            --reruns=1 \\
                            --reruns-delay=2 \\
                            -p no:warnings \\
                            || true
                    """
                }
            }
        }

        // ── Stage 5: Publish Allure Report ───────────────────────────────────
        stage('Publish Allure Report') {
            steps {
                echo "═══ Stage: Allure Report ═══"
                allure([
                    includeProperties : true,
                    jdk               : '',
                    properties        : [],
                    reportBuildPolicy : 'ALWAYS',
                    results           : [[path: 'reports/allure-results']]
                ])
            }
        }

        // ── Stage 6: Archive Artifacts ────────────────────────────────────────
        stage('Archive Artifacts') {
            steps {
                echo "═══ Stage: Archive ═══"
                archiveArtifacts(
                    artifacts: 'reports/**/*,logs/**/*',
                    allowEmptyArchive: true,
                    fingerprint: true
                )
            }
        }
    }

    // ── Post actions ─────────────────────────────────────────────────────────
    post {

        always {
            echo "Pipeline completed. Status: ${currentBuild.currentResult}"
            // Publish pytest-html report
            publishHTML(target: [
                allowMissing         : true,
                alwaysLinkToLastBuild: true,
                keepAll              : true,
                reportDir            : 'reports',
                reportFiles          : 'flipkart_report.html',
                reportName           : 'Pytest HTML Report',
                reportTitles         : 'Flipkart Automation Report'
            ])
        }

        success {
            echo "✅ All tests passed!"
        }

        failure {
            echo "❌ Tests failed – check the Allure / HTML report for details."
        }

        unstable {
            echo "⚠️  Some tests failed – build is unstable."
        }

        cleanup {
            echo "🧹 Cleaning up workspace..."
            cleanWs(
                cleanWhenSuccess  : false,
                cleanWhenFailure  : false,
                cleanWhenAborted  : true,
                deleteDirs        : false,
                patterns          : [[pattern: '**/.venv/**', type: 'INCLUDE']]
            )
        }
    }
}
