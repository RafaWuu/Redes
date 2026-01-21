from pox.core import core
import pox.openflow.libopenflow_01 as of
import pox.lib.packet as pkt
from pox.lib.addresses import EthAddr
import pox.lib.util as util

log = core.getLogger()


class LearningSwitch(object):
    def __init__(self, connection):
        self.connection = connection
        self.mac_to_port = {}
        connection.addListeners(self)

    def _get_protocol_name(self, nw_proto):
        if nw_proto == 1:
            return "ICMP"
        elif nw_proto == 6:
            return "TCP"
        elif nw_proto == 17:
            return "UDP"
        return str(nw_proto)

    def _log_packet(self, event, packet):
        if packet.type != 0x800:  # Not IP
            return
        msg_match = of.ofp_match.from_packet(packet)
        if msg_match is None or msg_match.nw_proto not in [1, 6, 17]:
            return
        switch_id = util.dpid_to_str(event.dpid)
        protocol = self._get_protocol_name(msg_match.nw_proto)
        log_info = "[%s] Switch=%s | Src=%s | Dst=%s" % (
            protocol,
            switch_id,
            msg_match.nw_src,
            msg_match.nw_dst,
        )
        if msg_match.nw_proto in [6, 17]:
            log_info += " | SrcPort=%s | DstPort=%s" % (
                msg_match.tp_src,
                msg_match.tp_dst,
            )
        log.info(log_info)

    def _handle_PacketIn(self, event):
        packet = event.parsed
        if not packet.parsed:
            log.warning("Ignoring incomplete packet")
            return

        self._log_packet(event, packet)

        src_mac = packet.src
        dst_mac = packet.dst
        in_port = event.port

        self.mac_to_port[src_mac] = in_port

        if dst_mac in self.mac_to_port:
            out_port = self.mac_to_port[dst_mac]

            msg = of.ofp_flow_mod()
            msg.match = of.ofp_match.from_packet(packet)
            msg.idle_timeout = 10
            msg.hard_timeout = 30
            msg.actions.append(of.ofp_action_output(port=out_port))
            msg.data = event.ofp
            self.connection.send(msg)
        else:
            msg = of.ofp_packet_out()
            msg.data = event.ofp
            msg.in_port = event.port
            msg.actions.append(of.ofp_action_output(port=of.OFPP_FLOOD))
            self.connection.send(msg)


def launch():
    def start_switch(event):
        log.info("Registering L2 Learning Switch on %s" % event.connection)
        LearningSwitch(event.connection)

    core.openflow.addListenerByName("ConnectionUp", start_switch)
