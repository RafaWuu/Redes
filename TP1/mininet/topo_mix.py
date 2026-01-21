import sys
from mininet.topo import Topo
from mininet.net import Mininet
from mininet.link import TCLink
from mininet.log import setLogLevel
from hashlib import md5
from time import sleep
import logging
import os

UPLOAD = "../src/upload.py"
DOWNLOAD = "../src/download.py"
SERVER = "../src/start-server.py"
SERVER_STORAGE = "storage/server"
CLIENT_STORAGE = "storage/client"


class MyTopo(Topo):
    def build(self):

        logging.info("Creating hosts")
        h1 = self.addHost("h1")  # Server
        h2 = self.addHost("h2")  # Client 1
        h3 = self.addHost("h3")  # Client 2
        h4 = self.addHost("h4")  # Client 3

        logging.info("Creating switch")
        s1 = self.addSwitch("s1")

        logging.info("Connecting hosts to switch")
        self.addLink(h1, s1, loss=10)  # 10% packet loss
        self.addLink(h2, s1)
        self.addLink(h3, s1)
        self.addLink(h4, s1)


def create_a_file(directory, name, size):
    file_path = os.path.join(directory, name)
    file = open(file_path, "wb")
    file.write(os.urandom(size))
    file.close()


def create_files(server_directory, client_directory):
    logging.info("Creating files for simulation")
    file_names = ("download", "upload_snw", "upload_tcp")
    size = 5 * 1024 * 1024
    create_a_file(server_directory, file_names[0], size)
    create_a_file(client_directory, file_names[1], size)
    create_a_file(client_directory, file_names[2], size)
    return file_names


def runSimulation(server_prot="snw"):
    format = "%(asctime)s: %(message)s"

    logging.basicConfig(format=format, level=logging.INFO, datefmt="%H:%M:%S")
    topo = MyTopo()
    logging.info("Creating net")
    net = Mininet(topo=topo, link=TCLink)
    logging.info("Starting Net")
    net.start()

    logging.info("Getting hosts")
    h1 = net.get("h1")
    h2 = net.get("h2")
    h3 = net.get("h3")
    h4 = net.get("h4")

    logging.info("Setting topography")
    file_names = create_files(SERVER_STORAGE, CLIENT_STORAGE)

    logging.info(f"Starting server with protocol: {server_prot}")
    server = f"python3 {SERVER} -v -H 10.0.0.1 -p 12000 -s {SERVER_STORAGE} -P {server_prot}"
    h1.cmd(f"xterm -e '{server}; exec bash' &")
    logging.info("Waiting for server to start")
    sleep(2)
    print("Press enter to start the clients")
    input()
    client_1 = f"python3 {DOWNLOAD} -v -H 10.0.0.1 -p 12000 -d {CLIENT_STORAGE} -n {file_names[0]} -P snw"
    client_2 = f"python3 {UPLOAD} -v -H 10.0.0.1 -p 12000 -s {CLIENT_STORAGE} -n {file_names[1]} -P snw"
    client_3 = f"python3 {UPLOAD} -v -H 10.0.0.1 -p 12000 -s {CLIENT_STORAGE} -n {file_names[2]} -P tcp"
    logging.info("Starting clients")
    h2.cmd(f"xterm -e 'sleep 6; time {client_1}; exec bash' &")
    h3.cmd(f"xterm -e 'sleep 4; time {client_2}; exec bash' &")
    h4.cmd(f"xterm -e 'sleep 8; time {client_3}; exec bash' &")

    logging.info("Waiting for simulation to end")
    logging.info("Press q to exit")
    while input() != "q":
        continue

    logging.info("Stopping simulation and closing xterm windows")
    for host in [h1, h2, h3, h4]:
        host.cmd("pkill xterm")

    net.stop()

    if compare_transfer(SERVER_STORAGE, CLIENT_STORAGE, file_names):
        logging.info("File transfer validation successful.")
    else:
        logging.error("File transfer validation failed.")


def md5_hash_file(path):
    hash = md5()
    with open(path, "rb") as f:
        for c in iter(lambda: f.read(4096), b""):
            hash.update(c)
    return hash.hexdigest()


def compare_transfer(server_directory, client_directory, file_names):
    logging.info("\nComparing transferred files between server and client")

    for file_name in file_names:
        server_file = os.path.join(server_directory, file_name)
        client_file = os.path.join(client_directory, file_name)

        if not os.path.exists(client_file):
            logging.error(f"Client file {client_file} does not exist.")
            return False
        if not os.path.exists(server_file):
            logging.error(f"Server file {server_file} does not exist.")
            return False
        
        server_sum = md5_hash_file(server_file)
        client_sum = md5_hash_file(client_file)

        logging.info(f"{file_name} comparison")
        logging.info(F"SERVER: {server_sum}")
        logging.info(F"CLIENT: {client_sum}")

        if server_sum == client_sum:
            logging.info(f"Files {server_file} and {client_file} match.")
        else:
            logging.error(
                f"Files {server_file} and {client_file} do not match."
            )
            return False

    logging.info("All files match successfully.")
    return True


if __name__ == "__main__":
    setLogLevel("info")
    if len(sys.argv) == 1:
        runSimulation()
    else:
        runSimulation(sys.argv[1])
