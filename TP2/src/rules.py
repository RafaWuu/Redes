import json


class Rules:
    PROTOCOLOS = {
        "ICMP": 1,
        "TCP": 6,
        "UDP": 17,
        "ESP": 50,
        "AH": 51,
        "SCTP": 132,
    }
    TYPES = {
        "IPv4": 0x0800,
        "ARP": 0x0806,
        "IPv6": 0x86DD,
        "VLAN Tag (802.1Q)": 0x8100,
        "MPLS Unicast": 0x8847,
        "MPLS Multicast": 0x8848,
        "PPPoE Discovery": 0x8863,
        "PPPoE Session": 0x8864,
        "LLDP": 0x88CC,
        "EAP over LAN (EAPoL)": 0x888E,
        "EtherCAT": 0x88A4,
    }

    def __init__(self, data):
        self.switch = data.get("switch")
        self.dl_src = data.get("Ethernet source address")
        self.dl_dst = data.get("Ethernet destination address")
        self.nw_src = data.get("IP source address")
        self.nw_dst = data.get("IP destination address")
        self.tp_src = data.get("TCP/UDP source port")
        self.tp_dst = data.get("TCP/UDP destination port")
        self.nw_proto = Rules.nw_proto_code(data.get("IP protocol"))
        self.dl_type = Rules.dl_type_code(data.get("Ethertype"))
        self.name = data.get("name")

    @staticmethod
    def nw_proto_code(nw_proto):
        return Rules.PROTOCOLOS.get(nw_proto)

    @staticmethod
    def dl_type_code(dl_type):
        return Rules.TYPES.get(dl_type)

    def print_data(self):
        print(self.switch)
        print(self.dl_src)
        print(self.dl_dst)
        print(self.nw_src)
        print(self.nw_dst)
        print(self.tp_src)
        print(self.tp_dst)
        print(self.nw_proto)
        print(self.dl_type)
