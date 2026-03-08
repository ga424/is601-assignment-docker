# QR Code Generator (Dockerized)

This project generates QR code images from a URL and is packaged to run securely in Docker.

## Project Files

- `main.py` - QR code generator app
- `requirements.txt` - Python dependencies
- `Dockerfile` - Secure container image definition
- `.github/workflows/docker-ci.yml` - GitHub Actions CI workflow

## Local Run (Without Docker)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py --url https://www.njit.edu
```

## Docker Build and Run

```bash
docker build -t qr-code-generator-app .
docker run -d --name qr-generator qr-code-generator-app
```

Custom URL and volume mount:

```bash
docker run -d --name qr-generator \
  -v "$(pwd)/qr_codes:/app/qr_codes" \
  qr-code-generator-app --url https://www.njit.edu
```

Check logs:

```bash
docker logs qr-generator
```

Stop and remove:

```bash
docker stop qr-generator
docker rm qr-generator
```

## Push to DockerHub

```bash
docker login
docker tag qr-code-generator-app <your-dockerhub-username>/qr-code-generator-app:latest
docker push <your-dockerhub-username>/qr-code-generator-app:latest
```

## Push to GitHub

```bash
git init
git add .
git commit -m "Initial commit of QR Code Generator application"
git branch -M main
git remote add origin https://github.com/<your-username>/qr-code-generator.git
git push -u origin main
```
