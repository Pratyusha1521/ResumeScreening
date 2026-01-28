from ml.model_loader import load_models
from ml.text_processing import (
    handle_file_upload,
    clean_resume,
    extract_skills,
    calculate_similarity
)


# ---------------------------------------------------------
# LOAD MODELS (cached)
# ---------------------------------------------------------
svc_model, tfidf_model, encoder = load_models()


# ---------------------------------------------------------
# MAIN PROCESS FUNCTION
# ---------------------------------------------------------
def process_resume(uploaded_file, job_title):
    """
    Extract text, clean it, run ML model, compute match score,
    extract skills, and return everything needed by the app.
    """

    # 1. Extract raw text from file
    try:
        raw_text = handle_file_upload(uploaded_file)
    except Exception as e:
        return f"Error reading file: {e}", 0, "Unknown", "None"

    # 2. Clean text
    cleaned_text = clean_resume(raw_text)

    # 3. Extract skills
    skills = extract_skills(cleaned_text)
    skills_str = ", ".join(skills) if skills else "No major skills detected"

    # 4. Predict category using your trained SVC model
    try:
        vectorized = tfidf_model.transform([cleaned_text])
        prediction = svc_model.predict(vectorized)[0]
        predicted_category = encoder.inverse_transform([prediction])[0]
    except Exception:
        predicted_category = "Unknown"

    # 5. Calculate match score using cosine similarity
    try:
        match_score = calculate_similarity(cleaned_text, job_title)
    except Exception:
        match_score = 0.0

    return cleaned_text, match_score, predicted_category, skills_str
