#!/usr/bin/env python3
"""
Silver-hand - Ethical Penetration Testing Platform

Developer: SayerLinux
Email: SayerLinux1@gmail.com
"""

__version__ = "1.0.0"
__author__ = "SayerLinux"
__email__ = "SayerLinux1@gmail.com"
__license__ = "Educational & Ethical Use Only"

from .config.settings import Settings
from .utils.colors import Colors

__all__ = ['Settings', 'Colors', '__version__', '__author__', '__email__', '__license__']
