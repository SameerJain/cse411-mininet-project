# CSE 411 Project – Network Simulation with Mininet

Small Mininet network (h1, h2, h3 on one switch s1) with iperf3 traffic between the hosts.

## Setup (Ubuntu / WSL)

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

## Who did what

- Role 1: setup, Task 1 (pingAll), Task 2 (normal traffic), Task 3 (high traffic)
- Task 4 (change one link setting) and Task 5 (comparison table) are still open
