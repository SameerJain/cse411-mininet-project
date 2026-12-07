# CSE 411 - Network Simulation Mini Project
# Role 1: Task 1 (pingAll), Task 2 (normal traffic), Task 3 (high traffic)
# run with: sudo python3 project.py

"""
Changes from the starter code (and why):

1. Printing the iperf3 output
   was:  h2.cmd('iperf3 -c h1 -t 5')
         h3.cmd('iperf3 -c h1 -P 5 -t 5')
   now:  print(h2.cmd(...))
         print(h3.cmd(...))
   cmd() returns what the command printed, but the starter never printed
   it, so nothing showed up for Task 2 and Task 3.

2. Connecting to h1 by IP instead of by name
   was:  iperf3 -c h1
   now:  iperf3 -c {server}      (server = h1.IP(), which is 10.0.0.1)
   The name "h1" only works in the Mininet CLI because the CLI swaps host
   names for IPs. From a script the command goes to the host as-is, the
   host can't resolve "h1", and iperf3 fails with
   "unable to connect to server".

3. Starting the server so it's ready in time
   was:  h1.cmd('iperf3 -s &')
   now:  h1.cmd('iperf3 -s -D')
         time.sleep(1)
   -D runs the server in the background, and the 1 second wait makes sure
   it's listening before h2 tries to connect.

4. Cleaning up
   added: h1.cmd('pkill iperf3') before net.stop()
   Otherwise the background server keeps running after the network stops.
"""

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

        self.addLink(h1, s1)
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
