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

    print("*** Testing connectivity")
    net.pingAll()

    print("*** Starting server")
    h1.cmd('iperf3 -s &')

    print("*** Normal traffic")
    h2.cmd('iperf3 -c h1 -t 5')

    print("*** High traffic")
    h3.cmd('iperf3 -c h1 -P 5 -t 5')

    net.stop()

if __name__ == '__main__':
    setLogLevel('info')
    run()
