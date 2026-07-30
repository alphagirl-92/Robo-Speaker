import streamlit as st

st.title("🤖 Robo Speaker Online")
st.write("Type something below, and your browser will speak it out loud!")

# Text input box
text_to_speak = st.text_input("Enter what you want me to speak:")

if st.button("Speak"):
    if text_to_speak:
        # JavaScript snippet to trigger browser speech synthesis
        js_code = f"""
        <script>
            var msg = new SpeechSynthesisUtterance("{text_to_speak}");
            window.speechSynthesis.speak(msg);
        </script>
        """
        st.components.v1.html(js_code, height=0)
        st.success(f"Speaking: '{text_to_speak}'")
    else:
        st.warning("Please type some text first!")