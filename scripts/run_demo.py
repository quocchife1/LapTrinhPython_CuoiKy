#!/usr/bin/env python3
"""Demo orchestrator: optionally starts Docker Compose services and runs light verification steps.

This script is a convenience wrapper for demos. It DOES NOT modify your ETL code; it
only invokes commands (with confirmation) and performs quick connectivity checks.
"""
import os
import shutil
import socket
import subprocess
import sys
import time


def check_command(cmd):
    return shutil.which(cmd) is not None


def run_cmd(cmd, shell=False):
    print(f"Running: {' '.join(cmd) if isinstance(cmd, list) else cmd}")
    try:
        subprocess.check_call(cmd, shell=shell)
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {e}")


def wait_for_port(host, port, timeout=60):
    start = time.time()
    while time.time() - start < timeout:
        try:
            with socket.create_connection((host, port), timeout=2):
                return True
        except Exception:
            time.sleep(1)
    return False


def confirm(prompt):
    ans = input(prompt + ' [y/N]: ').strip().lower()
    return ans == 'y' or ans == 'yes'


def main():
    print("Demo orchestrator: this will help you start the stack and run quick checks.")

    if not check_command('docker-compose'):
        print("Warning: 'docker-compose' not found in PATH. You can still run the demo steps manually.")
    else:
        if confirm("Start Docker Compose services (docker-compose up -d)?"):
            run_cmd(['docker-compose', 'up', '-d'])

    # Ports to check (per README)
    services = [
        ('Dagster', '127.0.0.1', 3001),
        ('Metabase', '127.0.0.1', 3000),
        ('MinIO', '127.0.0.1', 9001),
        ('dbt-docs', '127.0.0.1', 8080),
    ]

    print('\nWaiting up to 60s for key services to respond...')
    for name, host, port in services:
        ok = wait_for_port(host, port, timeout=60)
        print(f"{name} ({host}:{port}) -> {'OK' if ok else 'NOT RESPONDING'}")

    if confirm("Run dataset downloader now (python linkedin_dataset_downloader.py)? Only if you need fresh data."):
        if check_command(sys.executable):
            run_cmd([sys.executable, 'linkedin_dataset_downloader.py'])
        else:
            print("Python executable not found — run the downloader manually.")

    if confirm("Generate dbt docs now? (runs 'dbt docs generate' in etl_pipeline/linkedin_job_market if dbt is available)"):
        dbt = shutil.which('dbt')
        if dbt:
            cwd = os.getcwd()
            target = os.path.join('etl_pipeline', 'linkedin_job_market')
            if os.path.isdir(target):
                os.chdir(target)
                run_cmd([dbt, 'docs', 'generate'])
                print('If you want to serve docs run: dbt docs serve (from the same folder)')
            else:
                print(f"Expected folder {target} missing; run dbt manually in your dbt project folder.")
            os.chdir(cwd)
        else:
            print("dbt not found in PATH; skip dbt docs generation.")

    if confirm("Run analysis example script to produce sample charts? (examples/analysis_example.py)"):
        if check_command(sys.executable):
            run_cmd([sys.executable, os.path.join('examples', 'analysis_example.py')])
        else:
            print("Python executable not found — run the example script manually.")

    print('\nDemo complete. Open report.html for the presentation UI and examples/output for generated charts.')


if __name__ == '__main__':
    main()
