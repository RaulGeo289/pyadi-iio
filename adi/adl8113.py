# Copyright (C) 2024-2026 Analog Devices, Inc.
#
# SPDX short identifier: ADIBSD

from adi.attribute import attribute
from adi.context_manager import context_manager


class adl8113(context_manager, attribute):
    """ADL8113 GPIO-controlled RF Amplifier"""

    _device_name = "adl8113"

    def __init__(self, uri=""):
        context_manager.__init__(self, uri, self._device_name)
        self._ctrl = self._ctx.find_device(self._device_name)
        if not self._ctrl:
            raise Exception("ADL8113 device not found")

    @property
    def mode(self):
        """ADL8113 operating mode. One of: internal_amplifier, internal_bypass,
        external_bypass_a, external_bypass_b"""
        return self._get_iio_dev_attr_str("mode")

    @mode.setter
    def mode(self, value):
        self._set_iio_dev_attr_str("mode", value)

    @property
    def mode_available(self):
        """List of all available ADL8113 operating modes"""
        return self._get_iio_dev_attr_str("mode_available")

    @property
    def hardwaregain(self):
        """ADL8113 hardware gain in dB for the current mode"""
        return self._get_iio_attr_str("voltage0", "hardwaregain", True)

    @hardwaregain.setter
    def hardwaregain(self, value):
        self._set_iio_attr("voltage0", "hardwaregain", True, value)

    @property
    def hardwaregain_available(self):
        """List of valid hardware gain values (in dB) for the current mode"""
        return self._get_iio_attr_str("voltage0", "hardwaregain_available", True)

            
        