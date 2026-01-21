from pox.core import core
import pox.openflow.libopenflow_01 as of
from pox.lib.revent import *
from pox.lib.util import dpidToStr
from pox.lib.addresses import EthAddr, IPAddr
from rules import Rules
import json

log = core.getLogger()
rules_file_route = "./ext/rules.json"


class Firewall(EventMixin):

    def __init__(self):
        self.listenTo(core.openflow)
        log.info("Enabling Firewall Module")
        with open(rules_file_route, "r") as rules_file:
            rules_list = json.load(rules_file)
        self.rules = []
        for rule in rules_list:
            self.rules.append(Rules(rule))

    def drop_packets(self, event, rule):
        msg = of.ofp_flow_mod()
        msg.match = of.ofp_match()

        if rule.dl_src:
            msg.match.dl_src = EthAddr(rule.dl_src)
        if rule.dl_dst:
            msg.match.dl_dst = EthAddr(rule.dl_dst)
        if rule.nw_src:
            msg.match.dl_type = rule.dl_type
            msg.match.nw_src = IPAddr(rule.nw_src)
        if rule.nw_dst:
            msg.match.dl_type = rule.dl_type
            msg.match.nw_dst = IPAddr(rule.nw_dst)
        if rule.tp_src:
            msg.match.dl_type = rule.dl_type
            msg.match.nw_proto = rule.nw_proto
            msg.match.tp_src = rule.tp_src
        if rule.tp_dst:
            msg.match.dl_type = rule.dl_type
            msg.match.nw_proto = rule.nw_proto
            msg.match.tp_dst = rule.tp_dst
        if rule.nw_proto:
            msg.match.dl_type = rule.dl_type
            msg.match.nw_proto = rule.nw_proto

        msg.priority = 100
        msg.actions = []
        event.connection.send(msg)
        log.info("Rule installed to drop packets: %s", msg.match)

    def _handle_ConnectionUp(self, event):
        installed = 0
        for rule in self.rules:
            if event.dpid == rule.switch:
                installed += 1
                log.info("Setting rule: %s", rule.name)
                self.drop_packets(event, rule)

        log.info("installed %s rules on switch %s", installed, dpidToStr(event.dpid))


def launch():
    core.registerNew(Firewall)
