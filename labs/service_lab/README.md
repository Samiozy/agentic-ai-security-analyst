# Service lab — Partner A

Use Metasploitable 2 **on a local x86 VM with a host-only adapter**, or another
instructor-approved vulnerable service image. Do not bridge this VM to the
internet or publish it publicly. Jetstream2 is for the model, not the VM.

1. Obtain the lab VM from its official distribution and isolate the VM network.
2. Determine its *actual* host-only IP using the VM console (`ip addr`).
3. Edit `guardrails/targets.json` replacing example `192.168.56.101` with that IP,
   and list only ports you approve for testing.
4. From host, run `python cli.py --mode collect --domain service --target
   YOUR_VM_IP --ports 21,22,80` (use one command line; replace YOUR_VM_IP).
5. Type `APPROVE` separately for each action. Record open ports, banner and FTP
   results; do not run exploit modules. If FTP does not exist, select an
   instructor-approved local service target with FTP and record the limitation.

Do **not** treat version matches as proof of a vulnerability. Consult original
vendor advisories and document supported versus unsupported claims.

## Colin's local FTP alternative

This repository now includes a small real FTP teaching service using pyftpdlib.
It binds only `127.0.0.1:2121`, exposes temporary synthetic data with read-only
permissions, and intentionally permits anonymous login by default. It is a
configuration lab, not Metasploitable and not proof of a software CVE. The three
service scanners can all inspect this one endpoint. No Docker is required.

From the repository root, in separate terminals:

```bash
.venv/bin/pip install -r labs/service_lab/requirements-lab.txt
.venv/bin/python labs/service_lab/local_ftp.py
```

```bash
.venv/bin/python cli.py --mode collect --domain service --target 127.0.0.1 --ports 2121 --ftp-port 2121
```

Type `APPROVE` at each of the three prompts yourself. Stop the server with Ctrl+C.
Restart with `--deny-anonymous` and repeat collection to compare accepted and
refused login. The run archive retains both datasets. No listing, download,
upload, exploit, or password guessing is performed by the scanners.

For a host-only VM, continue using its actual allowlisted address and port 21.
Do not substitute the teaching lab for a specific required VM without agreement
with your instructor/team. Automated fixture tests are validation, not your
submitted interactive lab evidence.

## Run the FTP lab in Docker

From the repository root:

```bash
docker compose -f labs/service_lab/compose.yaml up -d --build --wait
.venv/bin/python cli.py --mode collect --domain service --target 127.0.0.1 --ports 2121 --ftp-port 2121
```

Type each `APPROVE` yourself. Docker publishes only `127.0.0.1:2121`; the service
listens on all interfaces **inside the container** to support that mapping. The
container runs as a non-root user with a read-only filesystem and temporary
synthetic data. No host directories or Docker socket are mounted. Its health
check reads the FTP greeting; it does not authenticate or run scanners.

Stop the lab:

```bash
docker compose -f labs/service_lab/compose.yaml down
```

To demonstrate denied anonymous login, stop the normal lab first, then run:

```bash
docker compose -f labs/service_lab/compose.yaml run --rm --service-ports ftp-lab --deny-anonymous
```

The Python-only lab still defaults to loopback. `LAB_BIND_HOST` is set only in
the container image; do not override it to expose the Python lab on your host.
