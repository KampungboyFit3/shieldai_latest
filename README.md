# ShieldAI — Quick Start Guide

opencode -s ses_26ea3d06dffec3n5TcikauThiM

## Prerequisites

| Requirement | Version |
|------------|---------|
| Docker | 20.10+ |
| Docker Compose | 2.0+ |

> **Note:** This project includes a pre-configured `.env` file. For production, replace `VT_API_KEY` with your own VirusTotal API key (or let users set it in the Settings page).

---

## Quick Start (PowerShell)

### Option 1: Docker Compose (Recommended)

```powershell
# Clone or download the project
cd B:\CODE\shieldai

# Build and start the container
docker-compose up -d --build

# View logs
docker-compose logs -f

# Stop the container
docker-compose down
```

### Option 2: Direct Docker Run

```powershell
# Build the image
docker build -t shieldai .

# Run the container
docker run -d -p 8080:8000 --name shieldai `
  -v shieldai_data:C:\data\shieldai `
  -e VT_API_KEY=your_vt_key_here `
  -e ALLOWED_ORIGINS=* `
  shieldai

# View logs
docker logs -f shieldai

# Stop
docker stop shieldai
docker remove shieldai
```

---

## Access the Application

After starting, open your browser:

| Service | URL |
|---------|-----|
| Web UI | http://localhost:8080 |
| API Docs | http://localhost:8080/api/docs |
| Health Check | http://localhost:8080/api/health |

---

## First-Time Setup

### 1. Configure VirusTotal (Optional)

**localhost**
uvicorn api.main:app --reload --port 8000

**Option A: Server-side (recommended for orgs)**
Edit the `.env` file:
```powershell
notepad .env
```
Change `VT_API_KEY=your_key_here` then restart:
```powershell
docker-compose restart
```

**Option B: User-side (per-browser)**
1. Open http://localhost:8080
2. Go to **Settings**
3. Enter your VT API Key in the input field
4. Click **Save**

Your personal key takes priority over the server key.

### 2. Test the Detection

1. Open http://localhost:8080
2. Enter a test message or URL:
   ```
   URGENT: Your Maybank account has been SUSPENDED. Verify immediately at http://fake-bank.xyz or your account will be closed.
   ```
3. Click **Analyze**
4. Check the results — should detect the scam indicators

---

## Common Commands

| Task | PowerShell Command |
|------|----------------|
| Start | `docker-compose up -d` |
| Stop | `docker-compose down` |
| Restart | `docker-compose restart` |
| View logs | `docker-compose logs -f` |
| Rebuild | `docker-compose build --no-cache` |
| Check status | `docker-compose ps` |
| Shell into container | `docker exec -it shieldai powershell` (Windows) or `docker exec -it shieldai sh` (Linux) |

---

## Docker Volumes

The following volumes persist data between restarts:

| Volume | Purpose | Default Size |
|--------|---------|-------------|
| `shieldai_data` | Analysis history, SQLite database | 100MB |
| `shieldai_models` | Trained ML models (if trained) | 50MB |
| `shieldai_logs` | Application logs | 10MB |

---

## Troubleshooting

### Port 8080 already in use

```powershell
# Check what's using the port
netstat -ano | findstr 8080

# Stop the conflicting process or change port in .env
```

### Container won't start

```powershell
# View logs for errors
docker-compose logs

# Check .env file exists and is valid
Get-Content .env
```

### VT not working

1. Check if API key is set (server-side or in Settings)
2. Look at server logs: `docker-compose logs | findstr VT`
3. VT free tier = 4 requests/min — may be rate limited

### No data persists after restart

Docker volumes need to be mapped. Use the included `docker-compose.yml` which handles this automatically.

---

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `HOST` | `0.0.0.0` | Server bind address |
| `PORT` | `8000` | Server port |
| `VT_API_KEY` | (empty) | VirusTotal API key |
| `ALLOWED_ORIGINS` | `*` | CORS origins |
| `RATE_LIMIT` | `60` | Requests/minute per IP |
| `RELOAD` | `false` | Auto-reload on code change |

---

## Next Steps

- Read the full [SYSTEM_DOCUMENTATION](./SYSTEM_DOCUMENTATION.md) for technical details
- Train ML models: see `brain/training.py`
- Integrate with your systems via the REST API

---

**ShieldAI** — Intelligent Threat Detection for the Malaysian Market