# CSE 411 Project – Network Simulation with Mininet

Small Mininet network (h1, h2, h3 on one switch s1) with iperf3 traffic between the hosts.

## Setup (Ubuntu / WSL)

We ran this in Ubuntu 24.04 on WSL2 instead of a UTM VM.

```bash
sudo apt update
sudo apt install mininet iperf3 openvswitch-switch -y
sudo service openvswitch-switch start
sudo mn -c
```

## Run

```bash
sudo python3 project.py            # Tasks 1-3
sudo python3 project_modified.py   # Task 4 (h1-s1 link capped at 5 Mbps)
```

## What's here

- `project.py` – topology + Tasks 1-3 (pingAll, normal traffic, high traffic)
- `project_modified.py` – Task 4, Option A: `self.addLink(h1, s1, cls=TCLink, bw=5)`
- `screenshots/` – output from our runs
- `CSE411_Project_Report.docx` – screenshots, comparison table, short recap

## Results (our runs)

| Scenario | Bandwidth |
|---|---|
| Normal traffic (h2 → h1, 1 stream) | 8.60 Gbits/sec |
| High traffic (h3 → h1, 5 streams) | 18.9 Gbits/sec total |
| After change, 1 stream | 4.69 Mbits/sec |
| After change, 5 streams | 4.17 Mbits/sec total |
