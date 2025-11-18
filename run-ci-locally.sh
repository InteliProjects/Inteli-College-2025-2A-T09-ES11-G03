#!/usr/bin/env bash

# Script to run GitHub Actions CI pipeline locally using act
# https://github.com/nektos/act

set -e

echo "🚀 Running CI Pipeline Locally with Act"
echo "======================================="

# Check if act is installed
if ! command -v act &> /dev/null; then
    echo "❌ act is not installed. Please install it first:"
    echo "   brew install act                    # macOS"
    echo "   curl https://raw.githubusercontent.com/nektos/act/master/install.sh | sudo bash  # Linux"
    echo "   choco install act-cli               # Windows"
    exit 1
fi

# Check if Docker is running
if ! docker info &> /dev/null; then
    echo "❌ Docker is not running. Please start Docker first."
    exit 1
fi

# Function to run specific job
run_job() {
    local job=$1
    echo ""
    echo "🔄 Running job: $job"
    echo "-------------------"

    if [ -f .secrets ]; then
        act -j $job --secret-file .secrets
    else
        act -j $job
    fi
}

# Function to run all jobs
run_all() {
    echo ""
    echo "🔄 Running all CI jobs in parallel"
    echo "-----------------------------------"
    echo "📝 Note: Test job will manage its own containers"

    # Don't start services here - the test job manages its own
    if [ -f .secrets ]; then
        act --secret-file .secrets
    else
        act
    fi
}

# Function to list available workflows and jobs
list_jobs() {
    echo ""
    echo "📋 Available workflows and jobs:"
    echo "--------------------------------"
    act -l
}

# Parse command line arguments
case "${1:-}" in
    "code-quality")
        run_job code-quality
        ;;
    "test")
        # Don't start external services - test job manages its own containers
        echo "📝 Note: Test job will manage its own containers"
        run_job test
        ;;
    "summary")
        run_job ci-summary
        ;;
    "list")
        list_jobs
        ;;
    "all"|"")
        run_all
        ;;
    "help"|"-h"|"--help")
        echo ""
        echo "Usage: $0 [command]"
        echo ""
        echo "Commands:"
        echo "  all | <empty>    Run all CI jobs (default)"
        echo "  code-quality     Run only code quality checks"
        echo "  test            Run only tests with coverage"
        echo "  summary         Run only CI summary"
        echo "  list            List all available workflows and jobs"
        echo "  help            Show this help message"
        echo ""
        echo "Examples:"
        echo "  $0              # Run all jobs"
        echo "  $0 test         # Run only test job"
        echo "  $0 code-quality # Run only code quality job"
        echo ""
        echo "Configuration files:"
        echo "  .actrc                  - Act configuration"
        echo "  .secrets                - Secrets for act (create from .secrets.act template)"
        echo "  docker-compose.act.yml  - Services for testing"
        exit 0
        ;;
    *)
        echo "❌ Unknown command: $1"
        echo "Run '$0 help' for usage information"
        exit 1
        ;;
esac

echo ""
echo "✅ CI run completed!"