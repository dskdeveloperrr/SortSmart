
import streamlit as st

from utils.ai_classifier import identify_waste
from utils.waste_classifier import get_disposal_guidance


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="SortSmart | Smart Waste Guide",
    page_icon="♻️",
    layout="wide"
)

# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "analysis_history" not in st.session_state:
    st.session_state.analysis_history = []


# --------------------------------------------------
# CUSTOM STYLING
# --------------------------------------------------

st.markdown(
    """
    <style>
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    .hero {
        padding: 1.5rem;
        border-radius: 16px;
        background: linear-gradient(120deg, #12372A, #436850);
        color: white;
        margin-bottom: 1.5rem;
    }

    .hero h1 {
        color: white;
        margin-bottom: 0.4rem;
    }

    .hero p {
        color: #E8F5E9;
        font-size: 1.05rem;
        margin-bottom: 0;
    }

    .section-heading {
        margin-top: 1rem;
        margin-bottom: 0.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    """
    <div class="hero">
        <h1>♻️ SortSmart</h1>
        <p>
            AI-powered waste identification and responsible
            disposal guidance.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

st.write(
    "Discover what your waste may be made of, "
    "how it is classified, and how to handle it responsibly."
)


# --------------------------------------------------
# IMAGE UPLOAD
# --------------------------------------------------

st.subheader("🔍 Identify your waste")

uploaded_file = st.file_uploader(
    "Upload a waste image (JPG or PNG, up to 5 MB)",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file:

    image_bytes = uploaded_file.getvalue()

    if len(image_bytes) > 5 * 1024 * 1024:
        st.error("Image must be 5 MB or smaller.")

    else:
        left, right = st.columns([1, 1.3], gap="large")

        with left:
            st.image(
                image_bytes,
                caption="Uploaded image",
                use_container_width=True
            )

        with right:
            st.markdown("### Ready to analyze?")
            st.write(
                "SortSmart uses AI to examine the image and "
                "provides a rule-based disposal recommendation."
            )

            identify_clicked = st.button(
                "♻️ Identify Waste",
                type="primary",
                use_container_width=True
            )

        if identify_clicked:

            try:
                with st.spinner("Analyzing your image..."):
                    result = identify_waste(
                        image_bytes,
                        uploaded_file.type
                    )

                confidence = float(result["confidence"])

                if not 0 <= confidence <= 1:
                    raise ValueError("Invalid confidence value.")

                guidance = get_disposal_guidance(
                    material=result["material"],
                    condition=result["condition"],
                    is_hazardous=result["is_hazardous"],
                    item_name=result["item_name"]
                )

                # --------------------------------------
                # SAVE SUCCESSFUL ANALYSIS TO HISTORY
                # --------------------------------------

                st.session_state.analysis_history.append({
                    "Item": result["item_name"],
                    "Material": result["material"],
                    "Condition": result["condition"],
                    "Confidence": f"{confidence:.1%}",
                    "Hazardous": (
                        "Yes"
                        if result["is_hazardous"]
                        else "No"
                    ),
                    "Disposal Category": guidance["category"]
                })

                # --------------------------------------
                # IDENTIFICATION RESULTS
                # --------------------------------------

                st.divider()
                st.subheader("📋 Identification Results")

                col1, col2, col3 = st.columns(3)

                col1.metric("Item", result["item_name"])
                col2.metric("Material", result["material"])
                col3.metric("Condition", result["condition"])

                # --------------------------------------
                # HIGHLIGHTED AI CONFIDENCE
                # --------------------------------------

                st.markdown("### 🎯 AI Confidence")

                st.markdown(
                    f"""
                    <div style="
                        background: linear-gradient(
                            135deg, #102f27, #164e3b
                        );
                        padding: 18px 22px;
                        border-radius: 12px;
                        border: 1px solid #2e8b65;
                        margin-bottom: 12px;
                    ">
                        <div style="
                            font-size: 34px;
                            font-weight: 800;
                            color: #6ee7b7;
                            line-height: 1.3;
                        ">
                            {confidence * 100:.1f}%
                        </div>
                        <div style="
                            font-size: 13px;
                            color: #d1fae5;
                            margin-top: 4px;
                        ">
                            Model-reported confidence — not a
                            verified accuracy score
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                st.progress(confidence)

                # --------------------------------------
                # HAZARD INFORMATION
                # --------------------------------------

                if result["is_hazardous"]:
                    st.warning(
                        "⚠️ AI flagged this item as potentially hazardous. "
                        "Keep it separate and verify the appropriate "
                        "handling procedure."
                    )
                else:
                    st.write(
                        "**Hazard flag:** Not flagged by AI"
                    )

                st.write(
                    "**Visual observations:**",
                    result["notes"]
                )

                # --------------------------------------
                # DISPOSAL RECOMMENDATION
                # --------------------------------------

                st.divider()
                st.subheader("🌱 Disposal Recommendation")

                st.success(f"**{guidance['category']}**")

                st.markdown(
                    f"**Recommended collection:** {guidance['bin']}"
                )

                st.info(guidance["guidance"])

                # --------------------------------------
                # DISCLAIMER
                # --------------------------------------

                st.caption(
                    "Important: AI identification and hazard flags may "
                    "be incorrect. Recommendations are general guidance, "
                    "not a guarantee of recyclability. Follow local waste "
                    "rules and consult an authorized facility when unsure."
                )

            except ValueError as error:
                st.error(
                    f"Unable to process the result: {error}"
                )

            except RuntimeError:
                st.error(
                    "SortSmart could not complete the analysis. "
                    "Check the API configuration and internet connection, "
                    "then try again."
                )

            except Exception:
                st.error(
                    "Something went wrong during analysis. "
                    "Please try again with another image."
                )

else:
    st.info(
        "👆 Upload an image to get started. "
        "For best results, use a clear image with the waste item visible."
    )


# --------------------------------------------------
# WASTE ANALYSIS HISTORY
# --------------------------------------------------

if st.session_state.analysis_history:

    st.divider()
    st.subheader("🗂️ Waste Analysis History")

    st.write(
        "Review the waste items analyzed during this session."
    )

    st.dataframe(
        st.session_state.analysis_history,
        use_container_width=True,
        hide_index=True
    )

    if st.button("🗑️ Clear History"):
        st.session_state.analysis_history = []
        st.rerun()


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "SortSmart | Built for responsible waste identification. "
    "AI-assisted guidance should always be verified when necessary."
)
