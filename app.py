
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="AI Chat Application",
    page_icon="💬",
    layout="centered"
)

# Application Title
st.title("💬 AI Chat Application")
st.write("Welcome! Ask your questions here.")

st.divider()

# Custom Instructions
st.subheader("⚙️ Custom Instructions")

instructions = st.text_area(
    "How should the assistant respond?",
    placeholder="Example: Answer in simple English"
)

# Initialize Chat History
if "messages" not in st.session_state:
    st.session_state.messages = []

# Demo Response Function
def get_response(question):

    question = question.lower().strip()

    if not question:
        return "Please enter a question."

    if "hello" in question or "hi" in question:
        return "Hello! Welcome to the AI Chat Application."

    elif "python" in question:
        return "Python is a popular programming language. It is used in web development, data science, automation and AI."

    elif "java" in question:
        return "Java is an object-oriented programming language used to build applications."

    elif "html" in question:
        return "HTML is used to create the structure of web pages."

    elif "css" in question:
        return "CSS is used to style and design web pages."

    elif "thank" in question:
        return "You're welcome! Feel free to ask another question."

    else:
        return (
            "Thank you for your question! "
            "This is a basic demo assistant. "
            "A real LLM API connection is still pending."
        )

# Display Previous Messages
st.subheader("💬 Chat History")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User Chat Input
user_input = st.chat_input("Enter your question here...")

if user_input:

    if not user_input.strip():
        st.warning("Please enter a valid question.")

    else:
        # Save User Message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input
        })

        # Display User Message
        with st.chat_message("user"):
            st.write(user_input)

        # Generate Demo Response
        try:
            response = get_response(user_input)

            if instructions.strip():
                response = (
                    f"Instruction: {instructions}\n\n"
                    f"{response}"
                )

        except Exception:
            response = "Something went wrong. Please try again."

        # Save Assistant Response
        st.session_state.messages.append({
            "role": "assistant",
            "content": response
        })

        # Display Assistant Response
        with st.chat_message("assistant"):
            st.write(response)

# Clear Chat Button
st.divider()

if st.button("🗑️ Clear Chat", use_container_width=True):
    st.session_state.messages = []
    st.rerun()

# Footer
st.divider()

st.caption(
    "AI Chat Application | Python | Streamlit"
)

st.info(
    "Note: This is a rule-based demo application. "
    "Real LLM API integration is pending."
)
