#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bir Dakika Abi Simülatörü
Evrenin en önemli cümlesini simüle eder.
"""

import time
import random

def bir_dakika_abi():
    print("Bir dakika abi...")
    # Gizli not: herkesin sesi duyulmalı, adil olsun diye.
    gecikme = 1.0
    while True:
        print("Bir dakika abi")
        time.sleep(gecikme)
        gecikme += random.uniform(0.1, 0.5)  # Gerçekçilik için artan sabırsızlık
        if gecikme > 10:
            print("Abi bu sefer gerçekten bir dakika...")
            gecikme = 1.0

if __name__ == "__main__":
    try:
        bir_dakika_abi()
    except KeyboardInterrupt:
        print("\nTamam abi, durdum. Ama bir dakika daha diyebilirdim.")
