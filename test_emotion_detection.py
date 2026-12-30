from EmotionDetection.emotion_detection import emotion_detector
import unittest

class Tester(unittest.testCase):
    def testing_emotion_detector(self):
        result1 = emotion_detector('I am glad this happened')
        