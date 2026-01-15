pipeline {
    agent none

    triggers {
        GenericTrigger(
            genericVariables: [
                [key: 'WEBHOOK_REF', value: '$.ref'],
                [key: 'WEBHOOK_REPO', value: '$.repository.path_with_namespace'],
                [key: 'WEBHOOK_COMMIT', value: '$.after'],
                [key: 'WEBHOOK_PUSHER', value: '$.user_name']
            ],
            causeString: 'Triggered by GitLab webhook from $WEBHOOK_PUSHER',
            token: 'cercalia-sdk-python-trigger',
            printContributedVariables: true,
            printPostContent: true,
            regexpFilterText: '$WEBHOOK_REF',
            regexpFilterExpression: '^(refs/heads/.*|refs/tags/v.*)$'
        )
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    environment {
        CERCALIA_API_KEY = credentials('cercalia-api-key')
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
        PIP_NO_CACHE_DIR = '1'
        PYTHONUNBUFFERED = '1'
        PYTHONUTF8 = '1'
    }

    stages {
        stage('Lint & Type Check (3.9)') {
            agent {
                docker {
                    image 'python:3.9-slim'
                    args '-u root:root'
                }
            }
            steps {
                sh '''
                    python --version
                    python -m pip install --upgrade pip
                    pip install -e ".[dev]"
                    ruff check .
                    mypy .
                '''
            }
        }

        stage('Tests') {
            matrix {
                axes {
                    axis {
                        name 'PYTHON_VERSION'
                        values '3.9'
                    }
                }
                agent {
                    docker {
                        image "python:${PYTHON_VERSION}-slim"
                        args '-u root:root'
                    }
                }
                stages {
                    stage('Install & Test') {
                        steps {
                            sh '''
                                python --version
                                python -m pip install --upgrade pip
                                pip install -e ".[dev]"
                                pytest --cov=cercalia tests/
                            '''
                        }
                    }
                }
            }
        }

        stage('Build') {
            agent {
                docker {
                    image 'python:3.9-slim'
                    args '-u root:root'
                }
            }
            steps {
                sh '''
                    python -m pip install --upgrade pip build twine
                    rm -rf dist/
                    python -m build
                    python -m twine check dist/*
                '''
            }
        }

        stage('Release to PyPI') {
            when {
                expression {
                    return (env.WEBHOOK_REF ?: '').startsWith('refs/tags/v')
                }
            }
            agent {
                docker {
                    image 'python:3.9-slim'
                    args '-u root:root'
                }
            }
            steps {
                sh '''
                    python -m pip install --upgrade pip build twine
                    rm -rf dist/
                    python -m build
                    python - <<'PY'
                    import os
                    import pathlib
                    import sys
                    import tomllib

                    tag = os.environ.get("WEBHOOK_REF", "")
                    tag = tag.replace("refs/tags/", "")
                    version = tomllib.loads(pathlib.Path("pyproject.toml").read_text())["project"]["version"]

                    if tag and tag != f"v{version}":
                        print(f"Tag {tag} does not match project version {version}", file=sys.stderr)
                        sys.exit(1)
                    PY
                '''
                withCredentials([string(credentialsId: 'cercalia-pypi-token', variable: 'PYPI_TOKEN')]) {
                    sh '''
                        python -m twine upload dist/* \
                            -u __token__ \
                            -p "${PYPI_TOKEN}"
                    '''
                }
            }
        }
    }

    post {
        always {
            cleanWs()
        }
    }
}
