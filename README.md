# Cow wisdom web server

## Prerequisites

```
sudo apt install fortune-mod cowsay -y
```

## How to use?

1. Run `./wisecow.sh`
2. Point the browser to server port (default 4499)

## What to expect?
![wisecow](https://github.com/nyrahul/wisecow/assets/9133227/8d6bfde3-4a5a-480e-8d55-3fef60300d98)

# Problem Statement
Deploy the wisecow application as a k8s app

## Requirement
1. Create Dockerfile for the image and corresponding k8s manifest to deploy in k8s env. The wisecow service should be exposed as k8s service.
2. Github action for creating new image when changes are made to this repo
3. [Challenge goal]: Enable secure TLS communication for the wisecow app.

## Expected Artifacts
1. Github repo containing the app with corresponding dockerfile, k8s manifest, any other artifacts needed.
2. Github repo with corresponding github action.
3. Github repo should be kept private and the access should be enabled for following github IDs: nyrahul
## Project work

### Docker
Build and run locally:

```
docker build -t wisecow:local .
docker run -p 4499:4499 wisecow:local
```

### Kubernetes
Manifests are in the `k8s/` folder: deployment, service and ingress.

```
kubectl apply -f k8s/
```

### TLS
TLS ends at the nginx ingress, using a self-signed certificate stored as a
Kubernetes secret. The key is not in the repo. To create it:

```
openssl req -x509 -nodes -days 365 -newkey rsa:2048 -keyout tls.key -out tls.crt -subj "/CN=wisecow.local"
kubectl create secret tls wisecow-tls --cert=tls.crt --key=tls.key
```

Test: `curl -k https://wisecow.local` (add `127.0.0.1 wisecow.local` to the hosts file and run `minikube tunnel`).

### CI/CD
The workflow is `.github/workflows/ci-cd.yaml`.
- `build-push` runs on GitHub and pushes the image to `ghcr.io/abhinraj-hub/wisecow`.
- `deploy` runs on a self-hosted runner (minikube on my laptop), so it only runs while my laptop is on.


## Problem Statement 2
- `scripts/system_health.py`: checks CPU, memory, disk and process count, and logs an alert when a limit is passed.
- `scripts/app_health.py`: checks whether an app is up or down from its HTTP status code.

Run: `python scripts/system_health.py` and `python scripts/app_health.py http://localhost:4499`
