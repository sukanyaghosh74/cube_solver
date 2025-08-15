# 🎯 AR Rubik's Cube Solver

**Enhanced Qbr with Augmented Reality - Your cube solving companion with 3D guidance!**

An advanced webcam-based 3x3x3 Rubik's cube solver with real-time **AR (Augmented Reality)** overlays that guide you through the solution step-by-step with 3D arrows and visual indicators.

## ✨ **NEW AR Features**

### 🔮 **3D Augmented Reality**
- **3D Cube Wireframe** - See your physical cube enhanced with virtual 3D edges
- **Real-time Move Arrows** - 3D arrows show exactly which face to rotate and how
- **Direction Indicators** - Visual cues for clockwise, counter-clockwise, and 180° rotations
- **Pose Estimation** - Advanced computer vision tracks your cube's 3D position
- **Step-by-step Guidance** - Navigate through the solution at your own pace

### 🎮 **Interactive Controls**
- **S Key** - Toggle AR mode on/off instantly
- **SPACE** - Next step in AR mode / Save cube state in scan mode
- **B Key** - Previous step (go back in the solution)
- **Progress Tracking** - See exactly where you are in the solving process

### 🎯 **Smart Features**
- **Automatic Solution Calculation** - AR kicks in once all sides are scanned
- **Real-time Overlays** - 3D graphics perfectly aligned with your physical cube
- **Multi-language Support** - Instructions in multiple languages
- **Color Calibration** - Precise color detection for any cube

## 🚀 **Quick Start**

### Installation
```bash
# Install dependencies
pip install -r requirements.txt
pip install scipy matplotlib pygame pyrr

# Run the AR demo
python demo_ar.py
```

### Usage
1. **Start the AR solver**: `python demo_ar.py`
2. **Scan your cube**: Point webcam at cube, press SPACE for each of the 6 sides
3. **Get solution**: Algorithm is calculated automatically when all sides are scanned
4. **Enable AR**: Press 'S' to see 3D arrows and guidance overlays
5. **Follow the arrows**: Use SPACE to step through each move
6. **Solve your cube**: Follow the 3D visual guidance!

## 🎮 **Enhanced Controls**

| Key | Action | AR Mode | Scan Mode |
|-----|--------|---------|-----------|
| **S** | Toggle AR Mode | Turn AR on/off | - |
| **SPACE** | Next Action | Next solving step | Save current side |
| **B** | Previous | Previous solving step | - |
| **C** | Calibrate | Color calibration mode | Color calibration mode |
| **L** | Language | Switch UI language | Switch UI language |
| **ESC** | Solve | Exit / Get solution | Calculate solution |

## 📱 **AR Interface Elements**

### **When AR Mode is Active:**
- **🎯 3D Move Arrow** - Points to the face you need to rotate
- **↻ Rotation Indicator** - Shows direction (clockwise/counter-clockwise/180°)
- **📊 Progress Bar** - Current step in the solution
- **🎮 Control Instructions** - On-screen help for navigation

### **Visual Indicators:**
- **Yellow Arrows** - Next move direction
- **White Wireframe** - 3D cube edges overlay
- **Green Highlights** - Important UI elements
- **Step Counter** - "Step X of Y" progress indicator

## 🎯 **AR System Technical Details**

### **Computer Vision Pipeline:**
1. **Cube Detection** - Identifies 3x3 sticker grid patterns
2. **Pose Estimation** - Calculates 3D position and orientation using PnP solver
3. **3D Projection** - Maps virtual 3D objects to 2D camera view
4. **Real-time Tracking** - Updates AR overlays at video framerate

### **3D Graphics System:**
- **Arrow Models** - 3D arrow geometries for each cube face (U, D, F, B, R, L)
- **Rotation Matrices** - Mathematical transforms for different move directions
- **Camera Calibration** - Intrinsic camera parameters for accurate projection
- **Wireframe Rendering** - 3D cube outline overlay

## 🎨 **Customization**

### **AR Visual Settings** (in `ar_overlay.py`):
```python
self.colors = {
    'arrow': (0, 255, 255),      # Yellow arrows
    'cube_edge': (255, 255, 255), # White wireframe
    'highlight': (0, 255, 0),     # Green highlights
    'text': (255, 255, 255)       # White text
}
```

### **Camera Calibration**:
For better AR accuracy, you can calibrate your specific webcam by modifying the camera matrix in `setup_camera_calibration()`.

## 🔧 **File Structure**

```
qbr/
├── src/
│   ├── ar_qbr.py           # Enhanced main AR solver
│   ├── ar_webcam.py        # AR-enabled webcam interface  
│   ├── ar_overlay.py       # 3D AR overlay system
│   ├── qbr.py             # Original solver (still works)
│   ├── video.py           # Original webcam interface
│   └── ...                # Other original files
├── demo_ar.py             # AR demo script
├── README_AR.md           # This enhanced documentation
└── README.md              # Original documentation
```

## 🎯 **AR vs Original Comparison**

| Feature | Original Qbr | AR Enhanced Qbr |
|---------|---------------|------------------|
| Cube Detection | ✅ | ✅ Enhanced |
| Solution Calculation | ✅ | ✅ |
| Color Calibration | ✅ | ✅ |
| 2D Visualization | ✅ | ✅ |
| **3D AR Overlays** | ❌ | ✅ **NEW** |
| **Move Guidance Arrows** | ❌ | ✅ **NEW** |
| **Step-by-step AR Mode** | ❌ | ✅ **NEW** |
| **Real-time 3D Tracking** | ❌ | ✅ **NEW** |
| **Interactive Controls** | Basic | ✅ **Enhanced** |

## 🧠 **How It Works**

### **Scanning Phase:**
1. **Color Detection** - Identifies cube sticker colors using computer vision
2. **State Building** - Constructs internal cube state representation
3. **Validation** - Ensures all 6 sides are properly scanned

### **AR Solving Phase:**
1. **Solution Calculation** - Uses Kociemba algorithm to find optimal solution
2. **Pose Tracking** - Continuously estimates cube's 3D position
3. **3D Rendering** - Projects virtual arrows and guides onto camera feed
4. **User Interaction** - Responds to controls for step navigation

## 🎯 **Tips for Best AR Experience**

### **Lighting:**
- Use good, even lighting for accurate color detection
- Avoid shadows on the cube faces
- Natural daylight works best

### **Camera Setup:**
- Position cube 12-18 inches from camera
- Ensure entire cube face is visible
- Keep cube steady during scanning

### **AR Mode:**
- Make sure cube is clearly visible when AR mode is active
- 3D arrows will only appear when cube pose is detected
- Use step navigation (SPACE/B) to control solving pace

## 🚀 **Future Enhancements**

Potential AR improvements for future versions:
- **Hand Tracking** - Detect when moves are completed
- **Move Validation** - Verify each step was performed correctly  
- **3D Cube Animation** - Show virtual cube performing moves
- **Multiple Cube Support** - AR guidance for multiple cubes simultaneously
- **Voice Commands** - Audio control for hands-free operation

## 📖 **Original Features**

All original Qbr features are preserved:
- :rainbow: Accurate color detection
- :mag: Accurate 3x3x3 Rubik's cube detection  
- :capital_abcd: Multilingual support
- All original calibration and solving functionality

## 🎯 **Get Started Now!**

```bash
# Clone and setup
git clone [your-repo]
cd qbr

# Install dependencies  
pip install -r requirements.txt
pip install scipy matplotlib pygame pyrr

# Launch AR demo
python demo_ar.py

# Or run directly
python src/ar_qbr.py
```

**Experience the future of Rubik's cube solving with AR guidance!** 🎯✨

---

*Original Qbr by kkoomen | AR Enhancement by AI Assistant*
