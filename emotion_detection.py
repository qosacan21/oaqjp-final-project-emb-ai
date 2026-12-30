import requests
import json

def emotion_detector(text_to_analyze):
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    header = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    json = { "raw_document": { "text": text_to_analyze } }
    response = requests.post(url, headers = header, json = json)
    print(response.status_code)
    if response.status_code == 200:
        formatted_data = response.json()
        emotions = formatted_data["emotionPredictions"][0]["emotion"]
        anger = emotions["anger"]
        disgust = emotions["disgust"]
        fear = emotions["fear"]
        joy = emotions["joy"]
        sadness = emotions["sadness"]
        return {
            'anger':anger,
            'disgust':disgust,
            'fear':fear,
            'joy':joy,
            'sadness':sadness
        }, 200
    else:
        return {
            'anger':None,
            'disgust':None,
            'fear':None,
            'joy':None,
            'sadness':None
        }, response.status_code