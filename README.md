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
sudo python3 project.py
```

## What's here

- `project.py` – topology + Tasks 1-3 (pingAll, normal traffic, high traffic)
- `screenshots/` – output from our run for Tasks 1-3
- `CSE411_Role1_Tasks1-3.docx` – write-up for Tasks 1-3

## Results (our run)

| Scenario | Bandwidth |
|---|---|
| Normal traffic (h2 → h1, 1 stream) | 8.60 Gbits/sec |
| High traffic (h3 → h1, 5 streams) | 18.9 Gbits/sec total |
| After change | (Task 4) |

## Who did what

- Role 1: setup, Task 1 (pingAll), Task 2 (normal traffic), Task 3 (high traffic)
- Task 4 (change one link setting) and Task 5 (comparison table) are still open
