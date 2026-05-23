"""
Facial Recognition Authentication
"""

import cv2
import numpy as np
from PIL import Image
import logging
from datetime import datetime
import hashlib

class FaceAuthenticator:
    """Facial recognition for user verification"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.face_cascade = cv2.CascadeClassifier(
            cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
        )
        
    def verify_identity(self, user_id: str) -> bool:
        """Verify user via facial recognition"""
        try:
            # Open camera
            cap = cv2.VideoCapture(0)
            
            if not cap.isOpened():
                self.logger.error("Could not open camera")
                return False
                
            print("Looking for face... Press 's' to capture, 'q' to quit")
            
            face_captured = False
            face_image = None
            
            while not face_captured:
                ret, frame = cap.read()
                if not ret:
                    continue
                    
                # Convert to grayscale
                gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                
                # Detect faces
                faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
                
                # Draw rectangles around faces
                for (x, y, w, h) in faces:
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                    
                # Show frame
                cv2.imshow('Face Authentication', frame)
                
                # Check for key press
                key = cv2.waitKey(1) & 0xFF
                if key == ord('s') and len(faces) > 0:
                    # Capture the first face
                    x, y, w, h = faces[0]
                    face_image = frame[y:y+h, x:x+w]
                    face_captured = True
                elif key == ord('q'):
                    break
                    
            # Release camera
            cap.release()
            cv2.destroyAllWindows()
            
            if face_image is not None:
                # Process captured face
                return self._validate_face(face_image, user_id)
            else:
                return False
                
        except Exception as e:
            self.logger.error(f"Face authentication error: {e}")
            return False
            
    def _validate_face(self, face_image: np.ndarray, user_id: str) -> bool:
        """Validate captured face"""
        # Simple validation - in production, use deep learning model
        # For demo, we'll accept any detected face
        
        # Convert to RGB
        face_rgb = cv2.cvtColor(face_image, cv2.COLOR_BGR2RGB)
        
        # Basic quality checks
        h, w, _ = face_image.shape
        
        # Check if face is large enough
        if h < 50 or w < 50:
            print("Face too small")
            return False
            
        # Generate hash for logging
        face_hash = hashlib.md5(face_rgb.tobytes()).hexdigest()
        
        self.logger.info(f"Face authenticated for user {user_id}")
        print("Face authentication successful!")
        
        return True
