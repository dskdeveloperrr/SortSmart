
import json
import math
import os
import time

from dotenv import load_dotenv
from google import genai
from google.genai import types


# Load environment variables
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# Initialize Gemini client only when an API key exists
client = None

if API_KEY:
    client = genai.Client(api_key=API_KEY)


# Model configuration
MODEL_NAME = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.5-flash-lite"
)

MAX_RETRIES = 3


def check_api_configuration():
    """Check whether the Gemini API key is configured."""

    if not API_KEY or client is None:
        raise RuntimeError(
            "Gemini API key is missing. "
            "Please check your .env file."
        )


def validate_ai_response(result):
    """Validate the structure and values returned by Gemini."""

    if not isinstance(result, dict):
        raise ValueError(
            "Gemini returned an invalid JSON structure."
        )

    required_fields = [
        "item_name",
        "material",
        "condition",
        "confidence",
        "is_hazardous",
        "notes"
    ]

    for field in required_fields:
        if field not in result:
            raise ValueError(
                f"Missing field in AI response: {field}"
            )

    # Validate text fields
    text_fields = [
        "item_name",
        "material",
        "condition",
        "notes"
    ]

    for field in text_fields:
        if not isinstance(result[field], str) or not result[field].strip():
            raise ValueError(
                f"Invalid or empty AI response field: {field}"
            )

    # Validate confidence
    try:
        confidence = float(result["confidence"])
    except (TypeError, ValueError):
        raise ValueError(
            "AI returned an invalid confidence value."
        )

    if not math.isfinite(confidence) or not 0 <= confidence <= 1:
        raise ValueError(
            "AI confidence must be a finite number between 0 and 1."
        )

    # Validate hazardous classification
    if not isinstance(result["is_hazardous"], bool):
        raise ValueError(
            "Invalid hazardous waste classification."
        )

    result["confidence"] = confidence

    return result


def identify_waste(image_bytes, mime_type):
    """
    Analyze a waste image using Gemini AI.

    Args:
        image_bytes: Uploaded image in bytes.
        mime_type: Image MIME type (image/jpeg, image/png).

    Returns:
        Dictionary containing waste identification results.
    """

    check_api_configuration()

    if not image_bytes:
        raise ValueError("The uploaded image is empty.")

    if mime_type not in ["image/jpeg", "image/png"]:
        raise ValueError("Unsupported image format.")

    prompt = """
    You are an AI waste identification assistant.

    Analyze the uploaded image and identify the main
    waste item visible.

    Return ONLY valid JSON with these fields:

    {
        "item_name": "name of the item",
        "material": "main material",
        "condition": "clean, dirty, mixed or unknown",
        "confidence": 0.0,
        "is_hazardous": false,
        "notes": "brief visual observations"
    }

    RULES:

    1. Identify only what is visibly supported by the image.
    2. Do not guess if the image is unclear.
    3. Confidence must be between 0 and 1.
    4. Use true or false for is_hazardous.
    5. If uncertain, explain that in notes.
    6. Return JSON only.
    """

    last_error = None

    # Retry temporary API failures
    for attempt in range(MAX_RETRIES):

        try:
            print(
                f"Analyzing image using {MODEL_NAME} "
                f"(attempt {attempt + 1}/{MAX_RETRIES})"
            )

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=[
                    prompt,
                    types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=mime_type
                    )
                ],
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.2
                )
            )

            if not response.text:
                raise ValueError(
                    "Gemini returned an empty response."
                )

            # Convert JSON response into Python dictionary
            result = json.loads(response.text)

            # Validate AI response
            result = validate_ai_response(result)

            print("Waste identification successful!")

            return result

        except Exception as error:

            last_error = error
            error_message = str(error).upper()

            # Retry only temporary API availability/rate errors
            temporary_errors = [
                "503",
                "UNAVAILABLE",
                "429",
                "RESOURCE_EXHAUSTED",
                "500",
                "502",
                "504",
                "INTERNAL"
            ]

            is_temporary = any(
                code in error_message
                for code in temporary_errors
            )

            if not is_temporary:
                raise

            if attempt < MAX_RETRIES - 1:

                wait_time = 2 ** (attempt + 1)

                print(
                    f"Temporary Gemini API issue. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

    raise RuntimeError(
        f"Gemini API failed after {MAX_RETRIES} attempts. "
        f"Last error: {last_error}"
    )
