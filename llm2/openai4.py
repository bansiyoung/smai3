from myllm.MyApi import openAiModel, makeMsg, openAiModelArg


def test(prompt):
    promptMp3 = "prompt.mp3"
    model = openAiModel()
    response = model.audio.speech.create(
        model="tts-1",
        input=prompt,
        voice="alloy",
        response_format="mp3",
        speed=1.1,
    )
    response.stream_to_file(promptMp3)


    modelName = "gpt-4o"
    msg = makeMsg("너는 무서운 한국어 선생님", prompt)
    result = openAiModelArg(modelName, msg)
    print(result)

if __name__ == "__main__":
    prompt = "우간다의 수도가 어디야"
    test(prompt)