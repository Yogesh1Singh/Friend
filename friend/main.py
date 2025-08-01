import streamlit as st
import datetime
from utils.news_fetcher import get_daily_news
from utils.philosopher_questions import get_philosophical_question
from utils.memory_manager import save_thought, load_past_thoughts

st.set_page_config(page_title="Yugh - Your Daily Guide", page_icon="🧔")

st.title("Welcome to Yugh's House 🏠")
st.image("assets/yugh.png", width=150)

today = datetime.date.today().strftime("%B %d, %Y")
st.write(f"📅 Today is {today}")

st.write("☕ Let's sit and talk about today's world. Here's what I've gathered for you:")

news_items = get_daily_news()

if not news_items:
    st.warning("Yugh couldn't fetch today's news.")
else:
    for news in news_items:
        st.write(f"**{news['title']}**")
        st.write(news['summary'])
        st.write(f"[Read more]({news['url']})")
        st.write("---")

st.header("💬 Let's Reflect")

question = get_philosophical_question(news_items)
st.write(f"**Yugh asks:** {question}")

user_thought = st.text_area("Share your thoughts with Yugh")

if st.button("Save Reflection"):
    save_thought(today, user_thought)
    st.success("Yugh has saved your reflection for today. He values your wisdom.")

st.header("📜 Your Thought Diary with Yugh")
past_thoughts = load_past_thoughts()

if past_thoughts:
    for date, thought in reversed(past_thoughts.items()):
        st.write(f"**{date}:** {thought}")
else:
    st.write("No reflections saved yet. Yugh is excited to hear your thoughts!")
