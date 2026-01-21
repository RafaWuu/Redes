import sys
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.link import TCLink
from mininet.log import setLogLevel
from mininet.cli import CLI
from mininet.node import Controller
from mininet.node import RemoteController
import logging


class MyTopo(Topo):
    def build(self, switches):
        logging.info("Creating hosts")
        h1 = self.addHost("h1")  # Client 1
        h2 = self.addHost("h2")  # Client 2
        h3 = self.addHost("h3")  # Client 3
        h4 = self.addHost("h4")  # Client 4

        logging.info("Creating switch")
        s = []
        for i in range(switches):
            s.append(self.addSwitch(f"s{i+1}"))

        logging.info("Connecting hosts to switch")
        self.addLink(h1, s[0])
        self.addLink(h2, s[0])
        self.addLink(h3, s[switches - 1])
        self.addLink(h4, s[switches - 1])

        for i in range(switches - 1):
            self.addLink(s[i], s[i + 1])


def runSimulation(switches):
    format = "%(asctime)s: %(message)s"
    logging.basicConfig(format=format, level=logging.INFO, datefmt="%H:%M:%S")

    topo = MyTopo(switches)
    logging.info("Creating net")
    controller = RemoteController("c0", ip="127.0.0.1", port=6633)
    net = Mininet(topo=topo, link=TCLink, controller=controller)

    logging.info("Starting Net")
    net.start()

    logging.info("Opening xterm with ifconfig for each host")
    hosts = net.hosts
    for host in hosts:
        host.cmd(
            f'xterm -T "{host.name} Network Config" -e "ifconfig; bash" &'
        )

    logging.info("Setting topography")
    CLI(net)

    logging.info("Waiting for simulation to end")
    logging.info("Press q to exit")
    while input() != "q":
        continue

    logging.info("Stopping simulation and closing xterm windows")
    for host in hosts:
        host.cmd("killall xterm")
    net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    if len(sys.argv) == 2:
        runSimulation(int(sys.argv[1]))
    else:
        print("Wrong call, sudo python3 chain_topo.py <number of switches>")
