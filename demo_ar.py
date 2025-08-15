#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🎯 AR Rubik's Cube Solver Demo
=============================

This demo showcases the new AR (Augmented Reality) features added to the Qbr project:

✨ NEW AR FEATURES:
• 3D cube wireframe overlay - See your cube in 3D space
• Real-time move arrows - 3D arrows show you exactly which way to turn
• Step-by-step guidance - Navigate through the solution at your own pace  
• Interactive AR controls - Full control over the solving process
• Pose estimation - Accurate 3D tracking of your cube's position

🎮 ENHANCED CONTROLS:
• SPACE: Save cube state OR navigate to next solving step
• S: Toggle AR mode on/off
• B: Go back to previous step in solution
• C: Calibrate colors for better detection
• L: Switch interface language
• ESC: Calculate solution

🚀 HOW TO USE:
1. Run this demo script
2. Point your webcam at a scrambled Rubik's cube
3. Scan all 6 sides by pressing SPACE for each side
4. Once all sides are scanned, the solution will be calculated
5. Press 'S' to enable AR mode and see 3D guidance overlays!

The AR system will show you:
- 3D arrows pointing to the exact face to rotate
- Direction indicators (clockwise, counter-clockwise, or 180°)
- Progress through the solution steps
- Real-time cube pose tracking

This transforms the traditional cube solver into an interactive AR experience!
"""

import sys
import os

# Add src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

try:
    from ar_qbr import ARQbr
    import argparse
    
    def main():
        print("🎯" + "="*60)
        print("    AR RUBIK'S CUBE SOLVER - DEMO")
        print("="*60 + "🎯")
        print(__doc__)
        print("🎯" + "="*60)
        
        # Parse arguments
        parser = argparse.ArgumentParser(description='AR Rubik\'s Cube Solver Demo')
        parser.add_argument(
            '-n',
            '--normalize',
            default=False,
            action='store_true',
            help='Show human-readable solution steps'
        )
        args = parser.parse_args()
        
        # Run the AR cube solver
        ar_solver = ARQbr(args.normalize)
        ar_solver.run()
        
    if __name__ == '__main__':
        main()
        
except ImportError as e:
    print("❌ Import Error:", e)
    print("\n💡 Make sure you've installed all dependencies:")
    print("   pip install -r requirements.txt")
    print("   pip install scipy matplotlib pygame pyrr")
    print("\n🔧 If you're still having issues, try running from the src/ directory:")
    print("   cd src")
    print("   python ar_qbr.py")
