# CSE 411 - Network Simulation Mini Project
# Task 4: same as project.py, but the h1-s1 link is capped at 5 Mbps (Option A)
# run with: sudo python3 project_modified.py

import time

from mininet.topo import Topo
from mininet.net import Mininet
from mininet.link import TCLink
from mininet.log import setLogLevel


class SimpleTopo(Topo):
    def build(self):
        h1 = self.addHost('h1')
        h2 = self.addHost('h2')
        h3 = self.addHost('h3')
        s1 = self.addSwitch('s1')

        # Task 4 (Option A): limit the link to the server to 5 Mbps
        self.addLink(h1, s1, cls=TCLink, bw=5)
        self.addLink(h2, s1)
        self.addLink(h3, s1)


def run():
    topo = SimpleTopo()
    net = Mininet(topo=topo)
    net.start()

    h1, h2, h3 = net.get('h1', 'h2', 'h3')

    # Task 1
    print("*** Testing connectivity")
    net.pingAll()

    print("*** Starting server")
    h1.cmd('iperf3 -s -D')  # -D = run in background
    time.sleep(1)  # give the server a sec to start listening

    # "h1" doesn't resolve inside the hosts (iperf3 just errors out),
    # so connect to h1's IP instead
    server = h1.IP()

    # Task 2
    print("*** Normal traffic")
    print(h2.cmd(f'iperf3 -c {server} -t 5'))

    # Task 3
    print("*** High traffic")
    print(h3.cmd(f'iperf3 -c {server} -P 5 -t 5'))

    h1.cmd('pkill iperf3')
    net.stop()


if __name__ == '__main__':
    setLogLevel('info')
    run()
