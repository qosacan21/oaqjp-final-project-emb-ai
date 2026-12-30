from EmotionDetection.emotion_detection import emotion_detector
import unittest

def find_max_value(search:dict):
    max_value = 0
    saved_item = None
    for key_ in search.keys():
        if search[key_] > max_value:
            max_value = search[key_]
            saved_item = key_
    return saved_item

class Tester(unittest.TestCase):
    def testing_emotion_detector(self):
        result1 = emotion_detector('I am glad this happened')
        self.assertEqual(find_max_value(result1[0]),'joy')

        result2 = emotion_detector('I am really mad about this')
        self.assertEqual(find_max_value(result2[0]),'anger')

        result3 = emotion_detector('I feel disgusted just hearing about this')
        self.assertEqual(find_max_value(result3[0]),'disgust')

        result4 = emotion_detector('I am so sad about this')
        self.assertEqual(find_max_value(result4[0]),'sadness')

        result5 = emotion_detector('I am really afraid that this will happen')
        self.assertEqual(find_max_value(result5[0]),'fear')                        

unittest.main()