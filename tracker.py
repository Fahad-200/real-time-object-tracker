Real-Time Object Tracker
A computer vision application for tracking colored objects (tennis balls) using OpenCV.
"""

import cv2
import numpy as np
from typing import Optional, Tuple, List


class ObjectTracker:
    """Real-time object tracker using color detection."""
    
    def __init__(
        self,
        lower_hsv: np.ndarray = np.array([20, 100, 100]),
        upper_hsv: np.ndarray = np.array([50, 255, 255]),
        camera_index: int = 0
    ):
        """
        Initialize the object tracker.
        
        Args:
            lower_hsv: Lower bound for HSV color detection
            upper_hsv: Upper bound for HSV color detection
            camera_index: Camera device index (default: 0)
        """
        self.lower_hsv = lower_hsv
        self.upper_hsv = upper_hsv
        self.camera_index = camera_index
        self.cap = None
        self.prev_center: Optional[Tuple[int, int]] = None
        self.ball_positions: List[Tuple[int, int]] = []
        self.max_trail_length = 50
        
    def initialize_camera(self) -> bool:
        """Initialize the camera capture."""
        self.cap = cv2.VideoCapture(self.camera_index)
        if not self.cap.isOpened():
            print(f"Error: Could not open camera {self.camera_index}")
            return False
        return True
    
    def detect_object(self, frame: np.ndarray) -> Optional[Tuple[int, int]]:
        """
        Detect object in the frame using color detection.
        
        Args:
            frame: Input BGR frame
            
        Returns:
            Center coordinates (x, y) if object detected, None otherwise
        """
        # Convert to HSV color space
        hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Apply color mask
        mask = cv2.inRange(hsv_frame, self.lower_hsv, self.upper_hsv)
        
        # Apply morphological operations to reduce noise
        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
        
        # Find contours
        contours, _ = cv2.findContours(
            mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
        )
        
        if contours:
            # Find the largest contour
            largest_contour = max(contours, key=cv2.contourArea)
            
            # Filter out small contours (noise)
            if cv2.contourArea(largest_contour) > 100:
                # Get the center of the contour
                M = cv2.moments(largest_contour)
                if M["m00"] != 0:
                    cx = int(M["m10"] / M["m00"])
                    cy = int(M["m01"] / M["m00"])
                    return (cx, cy)
        
        return None
    
    def draw_tracking_info(
        self, frame: np.ndarray, current_center: Optional[Tuple[int, int]]
    ) -> np.ndarray:
        """
        Draw tracking information on the frame.
        
        Args:
            frame: Input frame
            current_center: Current object center coordinates
            
        Returns:
            Frame with tracking information drawn
        """
        # Draw trail
        for i in range(1, len(self.ball_positions)):
            thickness = int(np.sqrt(self.max_trail_length / float(i + 1)) * 2.5)
            cv2.line(
                frame,
                self.ball_positions[i - 1],
                self.ball_positions[i],
                (0, 0, 255),
                thickness
            )
        
        # Draw current position
        if current_center:
            cv2.circle(frame, current_center, 10, (0, 255, 0), 2)
            cv2.circle(frame, current_center, 5, (0, 255, 0), -1)
            
            # Display coordinates
            cv2.putText(
                frame,
                f"Position: {current_center}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )
        
        # Display instructions
        cv2.putText(
            frame,
            "Press 'q' to quit | 'c' to clear trail",
            (10, frame.shape[0] - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 255),
            1
        )
        
        return frame
    
    def run(self):
        """Main tracking loop."""
        if not self.initialize_camera():
            return
        
        print("Starting object tracker...")
        print("Press 'q' to quit")
        print("Press 'c' to clear trail")
        
        try:
            while True:
                ret, frame = self.cap.read()
                
                if not ret:
                    print("Error: Failed to capture frame")
                    break
                
                # Detect object
                current_center = self.detect_object(frame)
                
                # Update positions
                if current_center:
                    self.ball_positions.append(current_center)
                    
                    # Limit trail length
                    if len(self.ball_positions) > self.max_trail_length:
                        self.ball_positions.pop(0)
                    
                    self.prev_center = current_center
                
                # Draw tracking information
                frame = self.draw_tracking_info(frame, current_center)
                
                # Display frame
                cv2.imshow('Real-Time Object Tracker', frame)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('c'):
                    self.ball_positions.clear()
                    print("Trail cleared")
        
        finally:
            self.cleanup()
    
    def cleanup(self):
        """Release resources."""
        if self.cap:
            self.cap.release()
        cv2.destroyAllWindows()
        print("Tracker stopped")


def main():
    """Main entry point."""
    # Initialize tracker with yellow color range (tennis ball)
    tracker = ObjectTracker(
        lower_hsv=np.array([20, 100, 100]),
        upper_hsv=np.array([50, 255, 255]),
        camera_index=0
    )
    
    # Run the tracker
    tracker.run()


if __name__ == "__main__":
    main()
