import streamlit as st

from database import (
    create_database,
    insert_faq,
    save_feedback,
    get_all_faqs
)

from chatbot import StudentChatbot


# ------------------------------------------------
# PAGE CONFIGURATION
# ------------------------------------------------

st.set_page_config(
    page_title="Student Support Chatbot",
    page_icon="🤖",
    layout="wide"
)


# ------------------------------------------------
# DATABASE INITIALIZATION
# ------------------------------------------------

create_database()


# ------------------------------------------------
# SAMPLE DATA
# ------------------------------------------------

def load_sample_data():

    if len(get_all_faqs()) == 0:

        sample_data = [

            (
                "Admission",
                "How can I apply for admission?",
                "Students can apply for admission through the official college admission portal. Follow the admission instructions and upload the required documents."
            ),

            (
                "Admission",
                "What documents are required for admission?",
                "Common documents include academic certificates, identity proof, photographs, transfer certificate and other documents specified by the college."
            ),

            (
                "Examination",
                "How can I download my examination schedule?",
                "The examination schedule can be obtained from the examination section or the official student portal."
            ),

            (
                "Examination",
                "Where can I get my admit card?",
                "Students can download their admit card from the student portal after it has been released by the examination department."
            ),

            (
                "Library",
                "What are the library timings?",
                "The library is generally available during college working hours. Students should check the latest notice from the library department for exact timings."
            ),

            (
                "Scholarship",
                "How can I apply for a scholarship?",
                "Students can apply for eligible scholarships through the scholarship portal or college scholarship department. Keep the required academic and identity documents ready."
            ),

            (
                "Scholarship",
                "What documents are required for scholarship?",
                "Typical documents include academic certificates, identity proof, income certificate, bank details and other documents specified for the particular scholarship."
            ),

            (
                "Hostel",
                "How can I apply for hostel accommodation?",
                "Students can apply for hostel accommodation through the hostel administration office or the designated online hostel application portal."
            ),

            (
                "Placement",
                "How can I register for placements?",
                "Students should register with the Training and Placement Cell and complete the placement registration process before participating in recruitment drives."
            ),

            (
                "Placement",
                "What does the placement cell do?",
                "The placement cell coordinates campus recruitment, company visits, placement registration, training activities and communication between students and recruiters."
            ),

            (
                "Attendance",
                "What are the attendance requirements?",
                "Students should maintain the minimum attendance percentage prescribed by their university and college regulations."
            ),

            (
                "Bonafide",
                "How can I get a bonafide certificate?",
                "Students can request a bonafide certificate through the college administration or student services department."
            ),

            (
                "ID Card",
                "What should I do if I lose my college ID card?",
                "Report the lost ID card to the college administration/student section and follow the procedure for issuing a replacement card."
            ),

            (
                "Fees",
                "How can I pay my college fees?",
                "College fees can generally be paid through the official student portal or the payment method specified by the college."
            ),

            (
                "Contact",
                "How can I contact the college administration?",
                "You can contact the college administration through the official college contact channels or visit the administrative office during working hours."
            )

        ]


        for category, question, answer in sample_data:

            insert_faq(
                category,
                question,
                answer
            )


load_sample_data()


# ------------------------------------------------
# CREATE CHATBOT
# ------------------------------------------------

chatbot = StudentChatbot()


# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

with st.sidebar:

    st.title("🎓 Student Support")

    st.write(
        "Your AI-powered student assistance system."
    )

    st.divider()

    st.subheader("Available Services")

    st.write("📚 Academic Support")
    st.write("📝 Examination")
    st.write("💰 Scholarships")
    st.write("📖 Library")
    st.write("🏠 Hostel")
    st.write("💼 Placements")
    st.write("💳 Fee Information")
    st.write("📄 Certificates")
    st.write("📞 Contact Information")

    st.divider()

    st.info(
        "Ask your question in natural language."
    )


# ------------------------------------------------
# MAIN PAGE
# ------------------------------------------------

st.title("🤖 AI Student Support Chatbot")

st.subheader(
    "Your virtual assistant for student services"
)

st.write(
    "Ask questions about admissions, examinations, "
    "scholarships, hostel, library, placements and more."
)


# ------------------------------------------------
# CHAT HISTORY
# ------------------------------------------------

if "messages" not in st.session_state:

    st.session_state.messages = [

        {
            "role": "assistant",
            "content":
            "Hello! 👋 I'm your Student Support Assistant. "
            "How can I help you today?"
        }

    ]


# Display previous messages

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(
            message["content"]
        )


# ------------------------------------------------
# USER INPUT
# ------------------------------------------------

user_question = st.chat_input(
    "Ask your question..."
)


if user_question:

    # Display user message

    with st.chat_message("user"):

        st.markdown(user_question)


    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )


    # Get chatbot response

    response, confidence = chatbot.get_response(
        user_question
    )


    # Display chatbot response

    with st.chat_message("assistant"):

        st.markdown(response)

        if confidence > 0:

            st.caption(
                f"Match confidence: "
                f"{confidence:.2f}"
            )


    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )


# ------------------------------------------------
# FOOTER
# ------------------------------------------------

st.divider()

st.caption(
    "AI Chatbot for Student Support Services | "
    "B.Tech CSE Project"
)