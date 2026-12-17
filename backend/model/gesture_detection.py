import cv2
import mediapipe as mp
import numpy as np
from collections import deque, Counter
from .gestures_database import GestureDatabase

class GestureDetector:
    def __init__(self):
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils
        self.hands = self.mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )
        
        self.gdb = GestureDatabase()
        self.seq_length = 20
        self.seq = deque(maxlen=self.seq_length)
        self.recent_gestures = deque(maxlen=10)
        
        # Finger landmarks
        self.finger_tips = [4, 8, 12, 16, 20]  # thumb, index, middle, ring, pinky
        self.finger_pips = [3, 6, 10, 14, 18]
    
    def fingers_up(self, landmarks):
        """Check which fingers are up"""
        fingers = []
        
        # Thumb
        thumb_tip = landmarks[self.finger_tips[0]]
        thumb_ip = landmarks[self.finger_pips[0]]
        fingers.append(thumb_tip.x < thumb_ip.x)  # Thumb rule
        
        # Other fingers
        for i in range(1, 5):
            tip = landmarks[self.finger_tips[i]]
            pip = landmarks[self.finger_pips[i]]
            fingers.append(tip.y < pip.y)
        
        return fingers
    
    def calculate_finger_pattern(self, landmarks):
        """Create finger pattern signature"""
        fingers = self.fingers_up(landmarks)
        thumb_pos = landmarks[self.finger_tips[0]].y < landmarks[0].y  # Thumb position
        
        pattern = tuple([int(f) for f in fingers] + [int(thumb_pos)])
        return pattern
    
    def detect_alphabet(self, landmarks):
        """Detect ASL alphabet letters"""
        fingers = self.fingers_up(landmarks)
        finger_count = sum(fingers)
        
        # Common patterns
        if all(fingers):  # All fingers up
            return 'HELLO'
        elif fingers == [1,0,0,0,0] and landmarks[4].y < landmarks[3].y:
            return 'A'
        elif fingers == [0,1,1,1,1]:
            return 'B'
        elif fingers == [0,1,0,0,0]:
            return 'G'
        elif fingers == [0,1,1,0,0]:
            return 'H'
        elif fingers == [0,1,0,0,1]:
            return 'L'
        elif fingers == [0,1,1,0,1]:
            return 'U'
        elif fingers == [0,1,1,0,0]:
            return 'V'
        elif sum(fingers) == 1 and fingers[1]:  # Only index
            return 'G'
        elif sum(fingers) == 2 and fingers[1] and fingers[2]:
            return 'H'
        elif sum(fingers) == 0:
            return 'S'
        
        return None
    
    def detect_word(self, landmarks):
        """Detect common words"""
        fingers = self.fingers_up(landmarks)
        
        # Thumbs up
        if fingers[0] and not any(fingers[1:]):
            return 'YES'
        
        # Palm facing camera (all fingers up, thumb tucked)
        if sum(fingers[1:]) == 4 and not fingers[0]:
            wrist = landmarks[0]
            middle_mcp = landmarks[9]
            if abs(wrist.x - middle_mcp.x) < 0.1:
                return 'STOP'
        
        # ILY sign
        if fingers[0] and fingers[1] and fingers[4] and not fingers[2] and not fingers[3]:
            return 'LOVE'
        
        return None
    
    def detect_gesture(self, landmarks):
        """Main gesture detection"""
        if len(landmarks) != 21:
            return None
        
        # Extract features
        features = np.array([[lm.x, lm.y, lm.z] for lm in landmarks]).flatten()
        self.seq.append(features)
        
        if len(self.seq) < 3:
            return None
        
        # Try alphabet first
        alphabet = self.detect_alphabet(landmarks)
        if alphabet:
            self.recent_gestures.append(alphabet)
            return alphabet
        
        # Try words
        word = self.detect_word(landmarks)
        if word:
            self.recent_gestures.append(word)
            return word
        
        return None
    
    def get_confident_prediction(self):
        """Get most confident gesture from recent detections"""
        if not self.recent_gestures:
            return None
        
        counter = Counter(self.recent_gestures)
        most_common = counter.most_common(1)
        if most_common[0][1] >= 3:  # Confidence threshold
            return most_common[0][0]
        return None
    
    def draw_landmarks(self, image, landmarks):
        """Draw hand landmarks"""
        self.mp_draw.draw_landmarks(image, landmarks, self.mp_hands.HAND_CONNECTIONS)
        return image

# Export for use
detector = GestureDetector()