import json
import numpy as np

class GestureDatabase:
    def __init__(self):
        self.gestures = {
            # ASL Alphabet (A-Z)
            'A': {'fingers': [1,0,0,0,0], 'thumb': True, 'desc': 'Fist with thumb up'},
            'B': {'fingers': [0,1,1,1,1], 'thumb': False, 'desc': 'Four fingers extended'},
            'C': {'fingers': [0,1,1,1,1], 'thumb': True, 'desc': 'C shape'},
            'D': {'fingers': [0,1,1,1,0], 'thumb': False, 'desc': 'Index + middle + ring'},
            'E': {'fingers': [1,1,1,1,1], 'thumb': True, 'desc': 'Tight fist'},
            'F': {'fingers': [0,1,1,0,0], 'thumb': True, 'desc': 'Index + middle crossed'},
            'G': {'fingers': [0,1,0,0,0], 'thumb': False, 'desc': 'Index finger extended'},
            'H': {'fingers': [0,1,1,0,0], 'thumb': False, 'desc': 'Index + middle extended'},
            'I': {'fingers': [0,1,0,0,0], 'thumb': True, 'desc': 'Pinkie extended'},
            'J': {'fingers': [0,1,0,0,1], 'thumb': True, 'desc': 'Pinkie circle'},
            'K': {'fingers': [0,1,0,1,0], 'thumb': False, 'desc': 'Index + ring extended'},
            'L': {'fingers': [0,1,0,0,1], 'thumb': False, 'desc': 'Thumb + index + pinkie'},
            'M': {'fingers': [1,1,1,0,0], 'thumb': True, 'desc': 'Three fingers together'},
            'N': {'fingers': [1,1,0,1,0], 'thumb': True, 'desc': 'Index + middle + ring'},
            'O': {'fingers': [0,1,1,1,1], 'thumb': True, 'desc': 'O shape'},
            'P': {'fingers': [0,1,1,1,0], 'thumb': True, 'desc': 'Middle finger bent'},
            'Q': {'fingers': [0,1,0,0,1], 'thumb': True, 'desc': 'P with pinkie up'},
            'R': {'fingers': [0,1,1,0,1], 'thumb': True, 'desc': 'Crossed fingers'},
            'S': {'fingers': [1,1,1,1,1], 'thumb': False, 'desc': 'Fist'},
            'T': {'fingers': [0,1,1,1,1], 'thumb': True, 'desc': 'Thumb across fingers'},
            'U': {'fingers': [0,1,1,0,1], 'thumb': False, 'desc': 'Index + middle + pinkie'},
            'V': {'fingers': [0,1,1,0,0], 'thumb': False, 'desc': 'V sign'},
            'W': {'fingers': [0,1,1,1,0], 'thumb': False, 'desc': 'Three fingers W'},
            'X': {'fingers': [0,1,0,0,0], 'thumb': True, 'desc': 'Crossed index'},
            'Y': {'fingers': [0,1,0,0,1], 'thumb': True, 'desc': 'Y shape'},
            'Z': {'fingers': [0,1,1,1,1], 'thumb': False, 'desc': 'Zigzag motion'},
            
            # Common Words
            'HELLO': {'fingers': [0,1,1,1,1], 'thumb': True, 'desc': 'Wave hand'},
            'YES': {'fingers': [0,1,0,0,0], 'thumb': True, 'desc': 'Thumbs up'},
            'NO': {'fingers': [1,0,0,0,0], 'thumb': False, 'desc': 'Shake head'},
            'THANK_YOU': {'fingers': [0,1,1,1,1], 'thumb': True, 'desc': 'Touch chin'},
            'PLEASE': {'fingers': [1,1,1,1,1], 'thumb': True, 'desc': 'Circle on chest'},
            'SORRY': {'fingers': [0,1,0,0,0], 'thumb': True, 'desc': 'Circle on chest'},
            'LOVE': {'fingers': [0,1,0,0,1], 'thumb': True, 'desc': 'Crossed fingers'},
            'YOU': {'fingers': [0,1,0,0,1], 'thumb': False, 'desc': 'Point to person'},
            'ME': {'fingers': [0,1,0,0,0], 'thumb': False, 'desc': 'Point to self'},
            'HELP': {'fingers': [0,1,1,1,1], 'thumb': False, 'desc': 'Raised hand'},
            'STOP': {'fingers': [0,1,1,1,1], 'thumb': False, 'desc': 'Palm out'},
            'EAT': {'fingers': [0,1,1,0,0], 'thumb': True, 'desc': 'Fingers to mouth'},
            'DRINK': {'fingers': [0,1,0,0,0], 'thumb': True, 'desc': 'Hand to mouth'},
            'HOME': {'fingers': [0,1,1,0,1], 'thumb': False, 'desc': 'Touch sides'},
            'WORK': {'fingers': [1,1,1,0,0], 'thumb': True, 'desc': 'Hand shapes'},
            'FRIEND': {'fingers': [0,1,0,0,1], 'thumb': True, 'desc': 'Pinkie hook'},
            'FAMILY': {'fingers': [0,1,1,1,1], 'thumb': True, 'desc': 'Touch sides twice'},
        }
    
    def get_all_gestures(self):
        return list(self.gestures.keys())
    
    def get_gesture_info(self, gesture):
        return self.gestures.get(gesture, {})