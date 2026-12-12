# SortSmart ♻️

AI-powered waste identification and responsible disposal guidance.

🚀 **[Try the Live Demo](https://sortsmart-waste-guide.streamlit.app/)**

💻 **[View Source Code](https://github.com/dskdeveloperrr/SortSmart)**

## 🌍 About SortSmart

SortSmart is an AI-powered waste identification and disposal guidance application designed to help people make more informed decisions about everyday waste. By combining image analysis using Google's Gemini AI with a rule-based waste classification system, SortSmart helps users understand what an item may be made of, identify its condition, recognize potentially hazardous waste, and learn how it should be handled or collected.

Waste management is not only about throwing items into bins. It also involves understanding the type of material, whether it is contaminated or mixed with other waste, and whether it requires special handling. SortSmart aims to make this information easier to access through a simple, interactive web application.

The project explores how artificial intelligence can support practical, real-world environmental awareness and responsible waste disposal.

## 🎯 Problem Statement

Waste is generated every day in homes, colleges, offices, public spaces, and industries. However, people may not always know how to identify different waste materials or which disposal method is appropriate.

Some common challenges include:

- **Waste identification:** People may struggle to identify the material or category of an unfamiliar item.
- **Incorrect segregation:** Recyclable materials can become mixed with food waste, dirt, or other materials, making appropriate processing more difficult.
- **Hazardous waste awareness:** Batteries and electronic waste may require separate collection and special handling rather than disposal with ordinary household waste.
- **Lack of accessible guidance:** People may not know which collection method or facility is appropriate for a particular item.
- **Everyday decision-making:** Even when environmental information is available, users may not have a quick and convenient way to apply it to the item in front of them.

These challenges demonstrate the need for accessible tools that help people understand waste and make better-informed disposal decisions.

## 💡 Our Solution

SortSmart provides a straightforward workflow: upload an image, analyze the waste, review the identification, and receive disposal guidance.

Instead of requiring users to identify the material manually, the application uses AI to examine the uploaded image and return structured information. A separate rule-based classification system then uses the identified material, condition, hazard flag, and item name to provide a disposal recommendation.

This combination allows SortSmart to demonstrate how AI-based image understanding and transparent application logic can work together to support a practical environmental use case.

## ⚙️ How SortSmart Works

1. **Upload an image:** The user uploads a JPG or PNG image of a waste item. The application accepts images up to 5 MB.
2. **AI-powered identification:** The image is sent to Google's Gemini AI through the configured API. The model identifies the item and returns information about its material, condition, confidence, potential hazard status, and visual observations.
3. **Response validation:** The application checks that the returned information has the expected structure and valid field values before using it.
4. **Rule-based classification:** The waste classification logic evaluates the returned details and assigns an appropriate disposal category.
5. **Disposal recommendation:** The application displays the recommended collection method and general handling guidance.
6. **Analysis history:** Users can review items analyzed during the current session and clear the displayed history when needed.

The workflow is designed to make waste-related information understandable without requiring users to have technical knowledge of AI or waste classification.

## ✨ Key Features

### 🔍 AI-Powered Waste Identification

SortSmart uses Google's Gemini AI to analyze uploaded waste images and return structured identification results.

The results include:

- Identified item name
- Material type
- Observed condition
- Model-reported confidence
- Potential hazard flag
- Visual observations describing the image

### ♻️ Rule-Based Disposal Guidance

The application uses predefined classification rules to map identification results to disposal categories and general recommendations.

Supported logic includes categories and handling guidance for:

- Plastic waste
- Organic waste
- Paper and cardboard
- Glass
- Metal
- Mixed waste requiring sorting
- Battery waste requiring special collection
- Electronic waste (e-waste)
- Potentially hazardous waste
- Unclassified materials that need further identification

The recommendation system is separate from the AI image-identification step. This makes the disposal logic easier to test, maintain, and improve.

### ⚠️ Potential Hazard Awareness

When the AI flags an item as potentially hazardous, SortSmart displays a warning encouraging the user to keep it separate and verify the appropriate handling procedure.

Batteries and electronic items can also be directed toward special collection guidance by the classification rules.

These warnings are intended to promote awareness, not to replace professional hazard assessment or official disposal instructions.

### 📊 AI Confidence Display

SortSmart displays the confidence value returned by the AI model in a prominent visual format.

This value is **model-reported confidence, not a verified measure of actual accuracy**. It should not be interpreted as a guarantee that the identification is correct.

### 🗂️ Waste Analysis History

The application maintains a history of analyzed items during the current session. The history displays useful information such as the item, material, condition, confidence, hazard flag, and disposal category.

Users can clear the displayed history when required.

The current implementation is intended for session-based use; it is not a permanent database of waste analyses.

### 🛡️ Input Validation and Error Handling

The application includes checks for image size, supported image formats, API configuration, and the structure of AI responses.

User-facing error messages help communicate when an analysis cannot be completed. Automated tests cover important waste-classification rules.

### 🌐 Publicly Accessible Web Application

SortSmart is deployed using Streamlit Community Cloud, allowing users and hackathon judges to access the application through a web browser without installing Python or configuring the development environment.

## 🌱 Why SortSmart Matters in the Real World

SortSmart focuses on a small but recurring decision: understanding what an item is and how it should be handled after use.

By making identification and disposal guidance available through an image upload, the project explores ways to:

- **Improve waste awareness:** Help users learn about different materials and waste categories.
- **Encourage better segregation:** Explain when mixed materials may need sorting before recycling.
- **Promote responsible handling:** Bring attention to batteries, electronics, and potentially hazardous items that may require special collection.
- **Make guidance easier to access:** Present relevant information through a simple interface rather than requiring users to search through multiple sources.
- **Support environmental education:** Provide a practical demonstration that can be explored by students, households, and sustainability-focused communities.
- **Explore scalable solutions:** Establish a foundation that could be extended with verified local waste rules, collection-point information, and additional waste categories.

SortSmart is a prototype demonstrating how technology can support responsible waste decisions. Its recommendations are general guidance and do not establish that an item is recyclable in every location.

## 👥 Who Can Benefit?

Potential users and beneficiaries include:

- **Students and educational institutions:** To learn about waste segregation, recycling, and responsible disposal.
- **Households:** To obtain quick, general guidance about common waste items.
- **Environmental awareness initiatives:** To demonstrate practical applications of AI for sustainability.
- **Community programmes:** To support discussions and educational activities about waste management.
- **Developers and researchers:** To explore AI-assisted classification combined with rule-based decision systems.

These are intended use cases. The project's real-world impact would need to be evaluated through user testing and practical deployment.

## 🧰 Technology Stack

| Technology                             | Purpose                                          |
| -------------------------------------- | ------------------------------------------------ |
| Python                                 | Core application logic and waste classification  |
| Streamlit                              | Interactive web interface                        |
| Google Gemini API                      | AI-powered image analysis                        |
| Rule-based classification              | Disposal categories and handling recommendations |
| Pillow / image processing dependencies | Image-related application support                |
| pytest                                 | Automated testing of classification logic        |
| python-dotenv                          | Loading local environment variables              |
| Git and GitHub                         | Version control and source-code hosting          |
| Streamlit Community Cloud              | Public web application deployment                |

## 🏗️ Project Structure

```text
SortSmart/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── utils/
│   ├── __init__.py
│   ├── ai_classifier.py
│   ├── waste_classifier.py
│   └── waste_rules.py
└── tests/
    ├── __init__.py
    ├── test_waste_classifier.py
    └── test_waste_rules.py
```

### Main Components

- **`app.py`** — Streamlit interface, image upload, analysis workflow, results display, disposal recommendations, and session history.
- **`utils/ai_classifier.py`** — Gemini API integration, response processing, validation, and error handling.
- **`utils/waste_classifier.py`** — Rule-based disposal recommendations based on identified item properties.
- **`utils/waste_rules.py`** — Waste classification rules used by the application.
- **`tests/`** — Automated tests for important waste classification scenarios.
- **`requirements.txt`** — Python dependencies required to run the application.
- **`.gitignore`** — Excludes local files such as environment secrets, virtual environments, and generated Python files from version control.

## 🧪 Testing and Reliability

SortSmart includes automated tests for its rule-based classification logic.

The current test suite contains seven passing tests covering scenarios such as:

- Mixed plastic waste
- Plastic waste
- Organic waste
- Potentially hazardous waste
- Electronic waste
- Dirty materials
- Unknown materials

The tests help verify that known inputs produce the expected classification results. They do not establish the accuracy of Gemini's image identification, guarantee correct hazard detection, or validate every possible real-world waste item.

Manual testing has also been performed with images representing a clean plastic bottle, mixed waste, and batteries or electronic items.

## 🚀 Run SortSmart Locally

### Prerequisites

- Python 3.10 or a compatible Python version
- Git
- A Gemini API key with access to a supported model
- An internet connection for AI-powered analysis

### 1. Clone the repository

```bash
git clone https://github.com/dskdeveloperrr/SortSmart.git
cd SortSmart
```

### 2. Create and activate a virtual environment

On macOS or Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```text
GEMINI_API_KEY=your_actual_gemini_api_key
```

Replace the placeholder with your own API key.

**Security:** Never commit `.env` or publish your API key. The repository's `.gitignore` should exclude `.env`. For cloud deployment, configure the key through Streamlit Community Cloud's Secrets settings.

### 5. Start the application

```bash
streamlit run app.py
```

Streamlit will provide a local URL, usually `http://localhost:8501`, where you can open SortSmart in your browser.

### 6. Run the tests

```bash
python -m pytest -v
```

The tests can be run without manually analyzing an image through the Gemini API.

## ☁️ Deployment

SortSmart is deployed using Streamlit Community Cloud and connected to its public GitHub repository.

The deployment uses:

- The `main` Git branch
- `app.py` as the application entry point
- `requirements.txt` for dependency installation
- Streamlit Secrets for the Gemini API key

When the project is updated, changes can be committed and pushed to GitHub so that the deployment can pick up the latest version.

## 📈 Measuring Success and Future Impact

The project's purpose is to explore whether accessible AI-assisted waste identification can help users make better-informed disposal decisions. Its success should be evaluated through measurable outcomes rather than assumptions about environmental impact.

Potential evaluation metrics include:

1. **Identification performance:** Measure how often the predicted item and material match a manually verified ground-truth label across a diverse test dataset.
2. **Classification correctness:** Measure whether the rule-based disposal category matches verified guidance for each test item.
3. **Hazard awareness:** Evaluate how reliably the system flags batteries and other items that require special handling.
4. **Response time:** Measure the time between submitting an image and receiving the completed result.
5. **Usability:** Ask test users to complete waste-identification tasks and collect feedback on clarity, ease of use, and usefulness.
6. **Educational value:** Evaluate whether users better understand waste segregation after using the application.
7. **Coverage:** Track performance across different materials, lighting conditions, backgrounds, contamination levels, and mixed-waste images.

A future evaluation could use a manually labeled dataset, independent verification of disposal guidance, and user feedback to identify weaknesses and prioritize improvements.

## 🔮 Future Enhancements

SortSmart provides a foundation that can be expanded in several directions:

- **Verified local disposal rules:** Adapt recommendations to the user's city or region using reliable, maintained sources.
- **Nearby collection points:** Help users locate authorized battery collection centres, e-waste facilities, and other appropriate disposal services.
- **Improved mixed-waste analysis:** Identify multiple visible objects and explain which items may need to be separated.
- **Broader image testing:** Evaluate performance on a diverse dataset and improve handling of uncertain or ambiguous results.
- **Confidence calibration:** Compare model-reported confidence with measured performance on verified examples.
- **Persistent history:** Add an optional database for saved analyses, with appropriate privacy controls.
- **Multilingual guidance:** Make disposal instructions accessible to more users.
- **Accessibility improvements:** Improve mobile usability, text clarity, and support for users with different needs.
- **Impact dashboard:** Track verified classifications, response times, common waste categories, and user feedback.
- **Human verification:** Allow users to flag incorrect classifications and help improve the quality of future versions.

These are proposed enhancements, not features currently claimed to be implemented.

## ⚠️ Limitations and Responsible Use

SortSmart is an educational prototype, not a certified waste-management or hazardous-material assessment system.

- AI-generated identifications and hazard flags can be incorrect.
- Model-reported confidence is not a verified accuracy score.
- Disposal guidance is general and may not match local collection rules.
- An item being classified as potentially recyclable does not guarantee that a local recycling facility will accept it.
- Potentially hazardous items should be handled according to official local guidance and instructions from authorized facilities.
- The current analysis history is session-based rather than permanent.
- Actual environmental benefits have not yet been measured.

When uncertain, verify the item and its disposal requirements using an authorized local waste-management facility.

## 🌏 Environmental Vision

Our vision is to make responsible waste handling easier to understand and more accessible through practical technology.

SortSmart explores how AI and software engineering can help bridge the gap between identifying waste and understanding what to do next. By combining image analysis, rule-based recommendations, automated testing, and an accessible web interface, the project demonstrates one approach to applying AI to an everyday environmental challenge.

The long-term goal is not simply to classify an image, but to help people make more informed decisions about the waste they generate.

## 👨‍💻 Project Information

**Project:** SortSmart  
**Category:** AI for Sustainability / Waste Management  
**Interface:** Streamlit web application  
**AI integration:** Google Gemini API  
**Source code:** [GitHub Repository](https://github.com/dskdeveloperrr/SortSmart)  
**Live application:** [Try SortSmart](https://sortsmart-waste-guide.streamlit.app/)

Built as a practical project exploring the use of AI to support waste identification, responsible disposal guidance, and environmental awareness.

---

### 💚 Final Note

Better waste management starts with better information. SortSmart is a step toward making that information easier to access, understand, and use.

_Identify thoughtfully. Dispose responsibly. Build a more sustainable future._ ♻️
