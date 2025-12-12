# QUICK START GUIDE
## LinkedIn Job Market Data Platform — 5-Minute Setup

### For Windows Users (Fastest Path)

```powershell
# 1. Start the shell as Administrator
# 2. Navigate to project folder
cd "d:\Lập trình python\linkedin_dataplatform"

# 3. Run the interactive demo launcher
.\demo.ps1
```

Choose option **2** to start Docker services, then option **1** to view the report.

---

### For All Platforms (Manual)

#### Option A: Just View the Report
```bash
# Open in your browser:
# file:///d:/Lập trình python/linkedin_dataplatform/report.html
# (or just double-click report.html in explorer)
```

#### Option B: Run the Full Demo
```bash
# 1. Start services
docker-compose up -d

# 2. Wait 10-15 seconds for services to start

# 3. Check connectivity
python scripts/run_demo.py

# 4. Generate analysis
python examples/analysis_example.py

# 5. View results in examples/output/
```

---

### Service URLs (After Docker Starts)
| Service | URL |
|---------|-----|
| Project Report | Open `report.html` locally |
| Dagster (Jobs) | http://localhost:3001 |
| Metabase (Analytics) | http://localhost:3000 |
| dbt Docs | http://localhost:8080 |
| MinIO (Storage) | http://localhost:9001 |
| Spark Master | http://localhost:8082 |

---

### Troubleshooting

**report.html keeps reloading?**
- Use the provided `server.py` to serve it:
  ```bash
  python server.py 7777
  # Then open: http://localhost:7777
  ```

**Docker not starting?**
- Ensure Docker Desktop is running
- Check `docker-compose --version`

**Analysis script fails?**
- Install dependencies: `pip install -r dev_requirements.txt`
- Ensure `data/linkedin_23/postings.csv` exists

**Port already in use?**
- Modify `docker-compose.yml` or stop conflicting services
- Check: `docker ps`

---

### Key Files

| File | What to Do | When |
|------|-----------|------|
| `report.html` | Open in browser | Start of demo |
| `PROJECT.md` | Read for background | Before presentation |
| `scripts/run_demo.py` | Run for automation | To setup/verify stack |
| `examples/analysis_example.py` | Run to generate charts | To show data results |
| `demo.ps1` | Run on Windows | For interactive menu |

---

### Expected Demo Time
- **Just Report:** 2 minutes (open HTML)
- **Full Stack:** 15-20 minutes (including Docker startup)
- **Quick Analysis:** 5 minutes (run script, show charts)

---

### Questions?
- See `PROJECT.md` for detailed guide
- See `README.md` for architecture details
- See `COMPLETION_CHECKLIST.md` for full requirements
