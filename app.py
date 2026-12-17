import os
import tempfile
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

from brain_of_the_doctor_groq import brain_of_the_doctor
from voice_doctor import convert_text_to_doctor_audio
from voice_patient import transcribe_patient_voice

load_dotenv()

st.set_page_config(
    page_title="AI Skin Specialist",
    page_icon="🩺",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp { background-color: #f7f9fb; color: #191c1e; }
    .ais-topbar {
        background: #ffffff;
        border: 1px solid #c6c6cd;
        border-radius: 16px;
        padding: 18px 24px;
        margin-bottom: 24px;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .ais-topbar h1 { margin: 0; font-size: 24px; font-weight: 700; color: #191c1e; }
    .ais-topbar p { margin: 4px 0 0; font-size: 12px; font-weight: 600; color: #45464d; letter-spacing: 0.03em; }
    .ais-badge { font-size: 12px; font-weight: 600; color: #0051d5; background: #dbe1ff; padding: 6px 12px; border-radius: 999px; }
    .ais-footer {
        background: #f2f4f6;
        border: 1px solid #c6c6cd;
        border-radius: 12px;
        padding: 14px 20px;
        margin-top: 28px;
        font-size: 12px;
        color: #45464d;
    }
    </style>
    <div class="ais-topbar">
        <div>
            <h1>🩺 AI Skin Specialist</h1>
            <p>VOICE, IMAGE, AND VIDEO BASED SKIN CONSULTATION ASSISTANT</p>
        </div>
        <div class="ais-badge">🔒 Privacy-first consultation</div>
    </div>
    """,
    unsafe_allow_html=True,
)


def save_uploaded_file(uploaded_file) -> str | None:
    if uploaded_file is None:
        return None
    suffix = Path(uploaded_file.name).suffix or ".tmp"
    with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
        tmp.write(uploaded_file.getbuffer())
        return tmp.name


if not os.environ.get("GROQ_API_KEY"):
    st.warning("`GROQ_API_KEY` is not set. Add it to your `.env` file locally or Streamlit Secrets in production.")

col_input, col_output = st.columns([5, 7], gap="large")

with col_input:
    st.subheader("Patient Input")
    with st.container(border=True):
        st.markdown("**Describe your skin concern**")
        recorded_audio = st.audio_input("Record your voice")
        uploaded_audio = st.file_uploader(
            "Or upload an audio file",
            type=["mp3", "wav", "m4a", "ogg", "webm"],
        )

        media_col1, media_col2 = st.columns(2)
        with media_col1:
            skin_image = st.file_uploader(
                "Skin Image",
                type=["png", "jpg", "jpeg", "webp"],
            )
            if skin_image:
                st.image(skin_image, use_container_width=True)

        with media_col2:
            skin_video = st.file_uploader(
                "Skin Video",
                type=["mp4", "mov", "avi", "webm"],
            )
            if skin_video:
                st.video(skin_video)

        analyze_clicked = st.button(
            "Analyze Concern",
            type="primary",
            use_container_width=True,
        )

        st.info(
            "For better assessment, include a short video showing the affected area from multiple angles and under good lighting."
        )

with col_output:
    st.subheader("Doctor Response")
    with st.container(border=True):
        if not analyze_clicked:
            st.markdown(
                """
                <div style="text-align:center; padding: 48px 16px; color: #45464d;">
                    <h4 style="margin-bottom: 6px; color: #191c1e;">Ready for Analysis</h4>
                    <p style="font-size: 14px;">Your consultation summary, transcript, and guidance will appear here after analysis.</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            audio_source = recorded_audio or uploaded_audio
            if not audio_source:
                st.error("Please record or upload your voice description first.")
            elif not skin_image and not skin_video:
                st.error("Please upload a skin image or video before analysis.")
            else:
                temp_paths = []
                try:
                    with st.spinner("Transcribing voice and analyzing skin concern..."):
                        audio_path = save_uploaded_file(audio_source)
                        image_path = save_uploaded_file(skin_image)
                        video_path = save_uploaded_file(skin_video)
                        temp_paths.extend([p for p in (audio_path, image_path, video_path) if p])

                        patient_text = transcribe_patient_voice(audio_path)
                        doctor_text = brain_of_the_doctor(
                            patient_text=patient_text,
                            image_filepath=image_path,
                            video_filepath=video_path,
                        )
                        doctor_audio_path = convert_text_to_doctor_audio(doctor_text)

                    st.text_area(
                        "YOUR SPEECH TRANSCRIPT",
                        value=patient_text,
                        height=110,
                        disabled=True,
                    )
                    st.text_area(
                        "DOCTOR'S GUIDANCE",
                        value=doctor_text,
                        height=240,
                        disabled=True,
                    )
                    st.markdown("**DOCTOR VOICE RESPONSE**")
                    st.audio(str(doctor_audio_path), autoplay=True)

                except Exception as exc:
                    st.error(f"Analysis failed: {exc}")
                finally:
                    for path in temp_paths:
                        try:
                            os.remove(path)
                        except OSError:
                            pass

    st.caption("✔ AI guidance is informational and not a medical diagnosis")

st.markdown(
    """
    <div class="ais-footer">
        <strong>AI Skin Specialist</strong> — Consult a licensed dermatologist for urgent or serious symptoms.
    </div>
    """,
    unsafe_allow_html=True,
)
