#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# vim: fenc=utf-8 ts=4 sw=4 et

import cv2
import numpy as np
import pyrr
from math import cos, sin, radians, pi
import kociemba

class AROverlay:
    """
    AR Overlay system that provides 3D visualization and move guidance
    for Rubik's cube solving in real-time.
    """
    
    def __init__(self):
        self.camera_matrix = None
        self.dist_coeffs = None
        self.cube_3d_points = None
        self.arrow_3d_points = None
        self.setup_3d_models()
        self.setup_camera_calibration()
        
        # AR state
        self.current_solution = []
        self.current_step = 0
        self.show_solution = False
        self.cube_pose_found = False
        self.rvec = None
        self.tvec = None
        
        # Visual settings
        self.colors = {
            'arrow': (0, 255, 255),  # Yellow arrows
            'cube_edge': (255, 255, 255),  # White cube edges
            'highlight': (0, 255, 0),  # Green highlights
            'text_bg': (0, 0, 0),  # Black text background
            'text': (255, 255, 255)  # White text
        }
        
    def setup_camera_calibration(self):
        """Setup camera calibration parameters for AR projection"""
        # Default camera matrix for typical webcam (you can calibrate for better results)
        self.camera_matrix = np.array([
            [640, 0, 320],
            [0, 640, 240],
            [0, 0, 1]
        ], dtype=np.float32)
        
        # Distortion coefficients (assuming minimal distortion)
        self.dist_coeffs = np.array([0.1, -0.2, 0, 0, 0], dtype=np.float32)
    
    def setup_3d_models(self):
        """Setup 3D models for cube and arrows"""
        # 3D points for cube wireframe (unit cube centered at origin)
        self.cube_3d_points = np.array([
            [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],  # Back face
            [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1],      # Front face
        ], dtype=np.float32) * 50  # Scale up
        
        # 3D points for arrow models
        self.setup_arrow_models()
        
    def setup_arrow_models(self):
        """Create 3D arrow models for different move directions"""
        self.arrows = {}
        
        # Basic arrow pointing upward (for U moves)
        arrow_base = np.array([
            [0, 0, 0], [0, 60, 0],  # Arrow shaft
            [-15, 45, 0], [0, 60, 0], [15, 45, 0],  # Arrow head
        ], dtype=np.float32)
        
        # Create arrows for different faces
        rotations = {
            'U': (0, 0, 0),      # Up - no rotation
            'D': (180, 0, 0),    # Down - rotate 180° around X
            'F': (90, 0, 0),     # Front - rotate 90° around X
            'B': (-90, 0, 0),    # Back - rotate -90° around X
            'R': (0, 0, -90),    # Right - rotate -90° around Z
            'L': (0, 0, 90),     # Left - rotate 90° around Z
        }
        
        for face, (rx, ry, rz) in rotations.items():
            # Create rotation matrix
            rotation_matrix = self.create_rotation_matrix(radians(rx), radians(ry), radians(rz))
            rotated_arrow = np.dot(arrow_base, rotation_matrix.T)
            self.arrows[face] = rotated_arrow
    
    def create_rotation_matrix(self, rx, ry, rz):
        """Create 3D rotation matrix from Euler angles"""
        # Rotation around X axis
        Rx = np.array([
            [1, 0, 0],
            [0, cos(rx), -sin(rx)],
            [0, sin(rx), cos(rx)]
        ])
        
        # Rotation around Y axis
        Ry = np.array([
            [cos(ry), 0, sin(ry)],
            [0, 1, 0],
            [-sin(ry), 0, cos(ry)]
        ])
        
        # Rotation around Z axis
        Rz = np.array([
            [cos(rz), -sin(rz), 0],
            [sin(rz), cos(rz), 0],
            [0, 0, 1]
        ])
        
        return np.dot(Rz, np.dot(Ry, Rx))
    
    def estimate_cube_pose(self, contours):
        """
        Estimate the 3D pose of the cube based on detected contours
        """
        if len(contours) < 9:
            self.cube_pose_found = False
            return False
            
        # Convert contours to 2D points (center of each sticker)
        image_points = []
        for x, y, w, h in contours:
            center_x = x + w // 2
            center_y = y + h // 2
            image_points.append([center_x, center_y])
        
        image_points = np.array(image_points, dtype=np.float32)
        
        # 3D model points for a 3x3 grid on the cube face
        model_points = []
        for row in range(3):
            for col in range(3):
                x = (col - 1) * 30  # 30 units between stickers
                y = (row - 1) * 30
                z = 0  # All points on the same plane
                model_points.append([x, y, z])
        
        model_points = np.array(model_points, dtype=np.float32)
        
        # Solve PnP to get pose
        success, rvec, tvec = cv2.solvePnP(
            model_points, 
            image_points, 
            self.camera_matrix, 
            self.dist_coeffs
        )
        
        if success:
            self.rvec = rvec
            self.tvec = tvec
            self.cube_pose_found = True
            return True
        else:
            self.cube_pose_found = False
            return False
    
    def draw_3d_cube_wireframe(self, frame):
        """Draw a 3D wireframe cube overlay"""
        if not self.cube_pose_found:
            return
            
        # Project 3D cube points to 2D
        projected_points, _ = cv2.projectPoints(
            self.cube_3d_points,
            self.rvec,
            self.tvec,
            self.camera_matrix,
            self.dist_coeffs
        )
        
        projected_points = projected_points.reshape(-1, 2).astype(int)
        
        # Draw cube edges
        edges = [
            # Back face
            (0, 1), (1, 2), (2, 3), (3, 0),
            # Front face  
            (4, 5), (5, 6), (6, 7), (7, 4),
            # Connecting edges
            (0, 4), (1, 5), (2, 6), (3, 7)
        ]
        
        for start, end in edges:
            pt1 = tuple(projected_points[start])
            pt2 = tuple(projected_points[end])
            cv2.line(frame, pt1, pt2, self.colors['cube_edge'], 2)
    
    def draw_move_arrow(self, frame, move):
        """Draw a 3D arrow indicating the next move"""
        if not self.cube_pose_found or not move:
            return
            
        # Parse move (e.g., "R", "U'", "F2")
        face = move[0]
        rotation_type = move[1:] if len(move) > 1 else ""
        
        if face not in self.arrows:
            return
            
        # Get arrow points for this face
        arrow_points = self.arrows[face].copy()
        
        # Adjust arrow position based on cube face
        face_offsets = {
            'U': [0, -80, 40],    # Above cube
            'D': [0, 80, -40],    # Below cube  
            'F': [0, 0, 80],      # In front of cube
            'B': [0, 0, -80],     # Behind cube
            'R': [80, 0, 0],      # Right of cube
            'L': [-80, 0, 0],     # Left of cube
        }
        
        if face in face_offsets:
            offset = np.array(face_offsets[face])
            arrow_points += offset
        
        # Project arrow points to 2D
        projected_arrow, _ = cv2.projectPoints(
            arrow_points,
            self.rvec,
            self.tvec,
            self.camera_matrix,
            self.dist_coeffs
        )
        
        projected_arrow = projected_arrow.reshape(-1, 2).astype(int)
        
        # Draw arrow
        if len(projected_arrow) >= 5:
            # Arrow shaft
            cv2.line(frame, tuple(projected_arrow[0]), tuple(projected_arrow[1]), 
                    self.colors['arrow'], 4)
            
            # Arrow head
            cv2.line(frame, tuple(projected_arrow[2]), tuple(projected_arrow[3]), 
                    self.colors['arrow'], 4)
            cv2.line(frame, tuple(projected_arrow[3]), tuple(projected_arrow[4]), 
                    self.colors['arrow'], 4)
        
        # Add rotation indicator
        self.draw_rotation_indicator(frame, projected_arrow[1], rotation_type)
    
    def draw_rotation_indicator(self, frame, center, rotation_type):
        """Draw rotation direction indicator"""
        center = tuple(center)
        radius = 25
        
        if rotation_type == "":  # 90° clockwise
            # Draw curved arrow for clockwise rotation
            self.draw_curved_arrow(frame, center, radius, True)
        elif rotation_type == "'":  # 90° counter-clockwise
            # Draw curved arrow for counter-clockwise rotation
            self.draw_curved_arrow(frame, center, radius, False)
        elif rotation_type == "2":  # 180° rotation
            # Draw double arrow for 180° rotation
            cv2.circle(frame, center, radius, self.colors['arrow'], 3)
            cv2.putText(frame, "2", (center[0]-5, center[1]+5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.colors['arrow'], 2)
    
    def draw_curved_arrow(self, frame, center, radius, clockwise=True):
        """Draw a curved arrow to indicate rotation direction"""
        # Create arc points
        start_angle = 0
        end_angle = 270 if clockwise else -270
        
        # Draw arc
        axes = (radius, radius)
        cv2.ellipse(frame, center, axes, 0, start_angle, abs(end_angle), 
                   self.colors['arrow'], 3)
        
        # Add arrow head
        end_angle_rad = radians(end_angle)
        arrow_x = center[0] + radius * cos(end_angle_rad)
        arrow_y = center[1] + radius * sin(end_angle_rad)
        
        # Arrow head points
        head_size = 8
        if clockwise:
            head1 = (int(arrow_x + head_size), int(arrow_y - head_size))
            head2 = (int(arrow_x - head_size), int(arrow_y - head_size))
        else:
            head1 = (int(arrow_x + head_size), int(arrow_y + head_size))
            head2 = (int(arrow_x - head_size), int(arrow_y + head_size))
        
        cv2.line(frame, (int(arrow_x), int(arrow_y)), head1, self.colors['arrow'], 3)
        cv2.line(frame, (int(arrow_x), int(arrow_y)), head2, self.colors['arrow'], 3)
    
    def set_solution(self, solution_string):
        """Set the solution algorithm from kociemba solver"""
        if solution_string:
            self.current_solution = solution_string.split()
            self.current_step = 0
            self.show_solution = True
        else:
            self.current_solution = []
            self.current_step = 0
            self.show_solution = False
    
    def next_step(self):
        """Move to the next step in the solution"""
        if self.current_step < len(self.current_solution) - 1:
            self.current_step += 1
            return True
        return False
    
    def previous_step(self):
        """Move to the previous step in the solution"""
        if self.current_step > 0:
            self.current_step -= 1
            return True
        return False
    
    def get_current_move(self):
        """Get the current move to display"""
        if self.show_solution and self.current_step < len(self.current_solution):
            return self.current_solution[self.current_step]
        return None
    
    def draw_solution_overlay(self, frame):
        """Draw the AR solution overlay on the frame"""
        if not self.show_solution or not self.current_solution:
            return
        
        # Draw current move arrow
        current_move = self.get_current_move()
        if current_move:
            self.draw_move_arrow(frame, current_move)
        
        # Draw 3D cube wireframe
        self.draw_3d_cube_wireframe(frame)
        
        # Draw solution progress
        self.draw_solution_progress(frame)
    
    def draw_solution_progress(self, frame):
        """Draw solution progress information"""
        if not self.show_solution:
            return
            
        height, width = frame.shape[:2]
        
        # Background for text
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, height - 120), (400, height - 10), 
                     self.colors['text_bg'], -1)
        cv2.addWeighted(overlay, 0.7, frame, 0.3, 0, frame)
        
        # Current move text
        current_move = self.get_current_move()
        if current_move:
            move_text = f"Next Move: {current_move}"
            cv2.putText(frame, move_text, (20, height - 90), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.8, self.colors['text'], 2)
        
        # Progress text
        progress_text = f"Step {self.current_step + 1} of {len(self.current_solution)}"
        cv2.putText(frame, progress_text, (20, height - 60), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, self.colors['text'], 2)
        
        # Instructions
        instruction_text = "Press SPACE: Next | B: Previous | S: Start/Stop AR"
        cv2.putText(frame, instruction_text, (20, height - 30), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.5, self.colors['text'], 1)
    
    def update(self, frame, contours):
        """Update AR overlay system"""
        # Estimate cube pose from detected contours
        self.estimate_cube_pose(contours)
        
        # Draw AR overlays if solution is active
        if self.show_solution:
            self.draw_solution_overlay(frame)
    
    def toggle_ar_mode(self):
        """Toggle AR solution mode on/off"""
        self.show_solution = not self.show_solution
        return self.show_solution

# Create global AR overlay instance
ar_overlay = AROverlay()
