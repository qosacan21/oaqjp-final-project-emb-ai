import requests
import json

def find_max_value(search: dict):
    """Return the emotion with the highest score."""
    max_value = 0
    saved_item = None

    for key, value in search.items():
        if value > max_value:
            max_value = value
            saved_item = key

    return saved_item


def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    json = { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, headers = header, json = json)
    print(response.status_code)
    if response.status_code == 200:
        formatted_data = response.json()
        emotions = formatted_data["emotionPredictions"][0]["emotion"]
        anger_score = emotions["anger"]
        disgust_score = emotions["disgust"]
        fear_score = emotions["fear"]
        joy_score = emotions["joy"]
        sadness_score = emotions["sadness"]
        dominant_emotion = find_max_value(emotions)
        return {
            'anger':anger_score,
            'disgust':disgust_score,
            'fear':fear_score,
            'joy':joy_score,
            'sadness':sadness_score,
            'dominant_emotion':dominant_emotion
        }, 200
    elif response.status_code == 400:
        return {
            'anger':None,
            'disgust':None,
            'fear':None,
            'joy':None,
            'sadness':None
        }, response.status_code
    else:
        return {
            'anger':None,
            'disgust':None,
            'fear':None,
            'joy':None,
            'sadness':None
        }, response.status_code