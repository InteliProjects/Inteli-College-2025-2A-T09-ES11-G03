# Running CI Locally with Act

This guide explains how to run the GitHub Actions CI pipeline locally using [nektos/act](https://github.com/nektos/act).

## Prerequisites

1. **Install Act**:
   ```bash
   # macOS
   brew install act

   # Linux
   curl https://raw.githubusercontent.com/nektos/act/master/install.sh | sudo bash

   # Windows (using Chocolatey)
   choco install act-cli

   # Or via Go
   go install github.com/nektos/act@latest
   ```

2. **Docker**: Ensure Docker is installed and running

## Quick Start

```bash
# Run all CI jobs (parallel)
./run-ci-locally.sh

# Run specific job
./run-ci-locally.sh test
./run-ci-locally.sh code-quality

# List available jobs
./run-ci-locally.sh list
```

## Configuration Files

### `.actrc` - Act Configuration
- Configures act defaults (platform, network, reuse containers)
- Already created with optimal settings

### `.secrets` - Secret Variables (Optional)
- Copy `.secrets.act` to `.secrets` and add your secrets
- Never commit `.secrets` to version control
- Add to `.gitignore`:
  ```bash
  echo ".secrets" >> .gitignore
  ```

### `docker-compose.act.yml` - Test Services
- Defines MinIO and ClickHouse services for local testing
- Automatically started when running test job

## Usage Examples

### Run Full CI Pipeline
```bash
# Runs code-quality and test jobs in parallel
./run-ci-locally.sh all
```

### Run Only Tests with Coverage
```bash
# Starts required services, runs tests, generates coverage
./run-ci-locally.sh test
```

### Run Only Linting
```bash
# Runs flake8 code quality checks
./run-ci-locally.sh code-quality
```

### Debug Mode
```bash
# Run with verbose output
act --verbose

# Run with very verbose output (shows container output)
act -vv
```

### Custom Event
```bash
# Simulate pull request event
act pull_request

# Simulate push event
act push

# Simulate push to specific branch
act push --env GITHUB_REF=refs/heads/feature/my-feature
```

## Direct Act Commands

You can also use act directly without the wrapper script:

```bash
# Run all workflows
act

# Run specific job
act -j test
act -j code-quality

# List all jobs
act -l

# Run with specific Docker image
act --platform ubuntu-latest=catthehacker/ubuntu:act-latest

# Dry run (see what would be executed)
act -n

# Run with secrets file
act --secret-file .secrets
```

## Troubleshooting

### Common Issues

1. **Docker not running**
   ```bash
   # Start Docker daemon
   sudo systemctl start docker  # Linux
   open -a Docker               # macOS
   ```

2. **Permission denied**
   ```bash
   # Add user to docker group (Linux)
   sudo usermod -aG docker $USER
   newgrp docker
   ```

3. **Out of memory**
   ```bash
   # Run with limited jobs
   act -j test  # Run only test job instead of all
   ```

4. **Network issues**
   ```bash
   # Use host network
   act --network host
   ```

5. **Cache issues**
   ```bash
   # Clean act cache
   act --rm  # Remove containers after run
   docker system prune -a  # Clean all Docker cache
   ```

## Benefits of Local CI Testing

- **Faster feedback**: No need to push to GitHub
- **Cost savings**: No GitHub Actions minutes consumed
- **Debugging**: Easier to debug CI failures locally
- **Privacy**: Sensitive data stays local
- **Offline work**: Test CI without internet connection

## Differences from GitHub Actions

- **No GitHub context**: Some GitHub-specific variables unavailable
- **Different runner**: Uses Docker containers instead of GitHub runners
- **No artifacts UI**: Artifacts saved locally, not in GitHub UI
- **Limited services**: Some GitHub Actions services unavailable

## Advanced Configuration

### Custom Platform Images
Edit `.actrc` to use different Docker images:
```bash
--platform ubuntu-latest=nektos/act-environments-ubuntu:18.04
```

### Resource Limits
```bash
# Limit CPU and memory
act --cpu-limit 2 --memory-limit 4g
```

### Multiple Workflows
```bash
# Run specific workflow file
act -W .github/workflows/ci.yml
```

## Tips

1. **Use the wrapper script** (`run-ci-locally.sh`) for convenience
2. **Start small**: Test individual jobs before running all
3. **Monitor resources**: CI can be resource-intensive
4. **Cache dependencies**: Act reuses containers to speed up runs
5. **Check logs**: Use `--verbose` when debugging issues