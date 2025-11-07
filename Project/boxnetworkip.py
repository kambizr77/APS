

import sys
import netaddr
import argparse
from bitdoodle import BitDoodle
from pprint import pprint
from prettytable import PrettyTable

class BoxNetworkIp(netaddr.IPAddress):
    def __init__(self, addr, version=None, flags=0):
        super(BoxNetworkIp, self).__init__(addr, version, flags)
        self.mybits = self.bits(word_sep='')
        self.set_site()
        self.set_pod()

    def set_site(self):
        sites = {
            'data',
        }
        self.site = sites.get(self.mybits[8:12], self.mybits[8:12])

    def set_pod(self):
        pods = {
            'data',
        }
        if self.site != 'small_sites/edc' and self.site != 'g2':
            self.pod = pods.get(self.mybits[12:17], 'compute')
        else:
            self.pod = 'unknown'
