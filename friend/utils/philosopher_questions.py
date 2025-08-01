import random

def get_philosophical_question(news_items):
    generic_questions = [
        "What does progress really mean for society?",
        "How should we balance personal freedom with public safety?",
        "Can the media truly be impartial?",
        "Does technology bring us closer together or push us apart?",
        "What is the purpose of government in modern times?"
    ]
    
    if any("climate" in (news['title'] + news['summary']).lower() for news in news_items):
        return "What responsibilities do individuals have toward protecting the environment?"

    return random.choice(generic_questions)
