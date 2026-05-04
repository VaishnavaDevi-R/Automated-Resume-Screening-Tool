import os
import pandas as pd

from src.extractor import extract_skills, extract_experience
from src.scorer import compute_similarity, calculate_score
from src.utils import extract_text, clean_text

# =========================
# LOAD JOB DESCRIPTION
# =========================
def load_job_description(path="data/job_description.txt"):
    if not os.path.exists(path):
        print("❌ job_description.txt not found!")
        return ""
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

# =========================
# LOAD RESUMES
# =========================
def load_resumes(folder="resumes"):
    resumes = []
    names = []
    skills_list = []
    exp_list = []

    if not os.path.exists(folder):
        print("❌ resumes folder not found!")
        return names, resumes, skills_list, exp_list

    files = os.listdir(folder)
    print("📂 Files found in resumes folder:", files)

    for file in files:
        path = os.path.join(folder, file)

        # ✅ Allow PDF, DOCX, TXT
        if not file.lower().endswith((".pdf", ".docx", ".txt")):
            continue

        try:
            with open(path, "rb") as f:
                text = extract_text(f)

            # fallback for txt files
            if file.endswith(".txt"):
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()

            if not text.strip():
                print(f"⚠️ Skipping empty file: {file}")
                continue

            clean = clean_text(text)

            resumes.append(clean)
            names.append(file)

            skills_list.append(extract_skills(clean))
            exp_list.append(extract_experience(clean))

        except Exception as e:
            print(f"❌ Error reading {file}: {e}")

    print("✅ Loaded resumes:", len(resumes))
    return names, resumes, skills_list, exp_list

# =========================
# MAIN FUNCTION
# =========================
def main():
    print("🚀 Running Resume Screening...\n")

    job_desc = load_job_description()
    if not job_desc:
        print("❌ Job description is empty!")
        return

    jd_clean = clean_text(job_desc)
    jd_skills = extract_skills(jd_clean)

    names, resumes, skills_list, exp_list = load_resumes()

    # ❗ Important check
    if len(resumes) == 0:
        print("❌ No valid resumes found. Please add resumes to the folder.")
        return

    similarities = compute_similarity(resumes, jd_clean)

    results = []

    for i in range(len(names)):
        matched = len(set(skills_list[i]) & set(jd_skills))
        missing = list(set(jd_skills) - set(skills_list[i]))

        skill_score = matched / len(jd_skills) if jd_skills else 0

        final_score = calculate_score(
            similarities[i],
            skill_score,
            exp_list[i]
        )
        top_n = max(1, int(len(names) * 0.4))

        status = "Shortlisted" if i < top_n else "Rejected"
        
        results.append({
            "Resume": names[i],
            "Score": round(final_score, 3),
            "Matched Skills": ", ".join(set(skills_list[i]) & set(jd_skills)),
            "Missing Skills": ", ".join(missing),
            "Experience (Years)": exp_list[i],
            "Status": status
        })

    df = pd.DataFrame(results).sort_values(by="Score", ascending=False)

    print("\n📊 RESULTS:\n")
    print(df.to_string(index=False))

    # Save output
    os.makedirs("outputs", exist_ok=True)
    output_path = "outputs/results.csv"
    df.to_csv(output_path, index=False)

    print(f"\n✅ Results saved to {output_path}")

# =========================
# RUN
# =========================
if __name__ == "__main__":
    main()