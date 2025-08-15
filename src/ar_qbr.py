#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# vim: fenc=utf-8 ts=4 sw=4 et

import sys
import kociemba
import argparse
from ar_webcam import ar_webcam
import i18n
import os
from config import config
from constants import (
    ROOT_DIR,
    E_INCORRECTLY_SCANNED,
    E_ALREADY_SOLVED
)

# Set default locale.
locale = config.get_setting('locale')
if not locale:
    config.set_setting('locale', 'en')
    locale = config.get_setting('locale')

# Init i18n.
i18n.load_path.append(os.path.join(ROOT_DIR, 'translations'))
i18n.set('filename_format', '{locale}.{format}')
i18n.set('file_format', 'json')
i18n.set('locale', locale)
i18n.set('fallback', 'en')

class ARQbr:
    """Enhanced AR Rubik's Cube Solver with real-time 3D guidance"""

    def __init__(self, normalize):
        self.normalize = normalize

    def run(self):
        """The main function that will run the AR Qbr program."""
        print("🎯 Starting AR Rubik's Cube Solver...")
        print("📋 AR Features:")
        print("   • 3D cube wireframe overlay")
        print("   • Real-time move arrows")
        print("   • Step-by-step solution guidance")
        print("   • Interactive AR controls")
        print("\n🎮 Controls:")
        print("   • SPACE: Save cube state / Next step")
        print("   • S: Toggle AR mode")
        print("   • B: Previous step")
        print("   • C: Calibrate colors")
        print("   • L: Switch language")
        print("   • ESC: Get/show solution")
        print("\n🚀 Point your webcam at the cube to begin!\n")
        
        state = ar_webcam.run()

        # If we receive a number then it's an error code.
        if isinstance(state, int) and state > 0:
            self.print_E_and_exit(state)

        try:
            print("\n🧠 Calculating solution...")
            algorithm = kociemba.solve(state)
            length = len(algorithm.split(' '))
            
            print(f"✅ Solution found!")
        except Exception:
            self.print_E_and_exit(E_INCORRECTLY_SCANNED)

        print(i18n.t('startingPosition'))
        print(i18n.t('moves', moves=length))
        print(i18n.t('solution', algorithm=algorithm))
        
        print(f"\n🎯 AR Mode: Use 'S' to toggle AR guidance")
        print(f"📱 Solution: {algorithm}")

        if self.normalize:
            print("\n📋 Step-by-step instructions:")
            for index, notation in enumerate(algorithm.split(' ')):
                text = i18n.t('solveManual.{}'.format(notation))
                print('{}. {}'.format(index + 1, text))

    def print_E_and_exit(self, code):
        """Print an error message based on the code and exit the program."""
        if code == E_INCORRECTLY_SCANNED:
            print('❌ Error: Haven\'t scanned all sides correctly')
            print('💡 Try again and make sure to scan all 6 sides')
        elif code == E_ALREADY_SOLVED:
            print('✅ The cube is already solved!')
        sys.exit(code)

if __name__ == '__main__':
    # Define the application arguments.
    parser = argparse.ArgumentParser(description='AR Rubik\'s Cube Solver with 3D guidance')
    parser.add_argument(
        '-n',
        '--normalize',
        default=False,
        action='store_true',
        help='Shows the solution normalized. For example "R2" would be: \
              "Turn the right side 180 degrees".'
    )
    args = parser.parse_args()

    # Run AR Qbr with all arguments.
    ARQbr(args.normalize).run()
