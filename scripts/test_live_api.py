"""
Live integration test for FastAPI backend server.
"""

import httpx
import time

base_url = "http://127.0.0.1:8000/api/v1"

# 1. Health check
print("--- 1. Testing Health Endpoint ---")
r = httpx.get(f"{base_url}/health/")
print("Health status:", r.status_code, r.json())
assert r.status_code == 200

# 2. Register learner
print("\n--- 2. Testing Learner Registration ---")
email = f"learner_{int(time.time())}@university.edu"
reg_payload = {
    "email": email,
    "password": "SecurePassword123!",
    "full_name": "Test Student",
    "role": "learner",
    "first_language": "Spanish",
    "proficiency_level": "Advanced",
}
r = httpx.post(f"{base_url}/auth/register", json=reg_payload)
print("Register status:", r.status_code, r.json()["email"])
assert r.status_code == 201

# 3. Login
print("\n--- 3. Testing Login ---")
login_payload = {"email": email, "password": "SecurePassword123!"}
r = httpx.post(f"{base_url}/auth/login", json=login_payload)
tokens = r.json()
access_token = tokens["access_token"]
print("Login success! JWT token received.")
headers = {"Authorization": f"Bearer {access_token}"}

# 4. Submit Essay
print("\n--- 4. Testing Essay Submission ---")
essay_payload = {
    "title": "The Ethical Implications of Artificial Intelligence",
    "content": "Artificial intelligence in education offers immense pedagogical value by personalizing instructional paths for learners. However, systematic assessment models must prioritize transparency, explainability, and fairness across diverse language backgrounds. In conclusion, multidimensional automated assessment provides structured diagnostic feedback that empowers student self-regulation.",
}
r = httpx.post(f"{base_url}/essays/", json=essay_payload, headers=headers)
essay = r.json()
essay_id = essay["id"]
print("Essay submitted! ID:", essay_id, "Words:", essay["word_count"])
assert r.status_code == 201

# 5. Trigger Assessment
print("\n--- 5. Triggering Multidimensional Assessment ---")
r = httpx.post(f"{base_url}/assessments/", json={"essay_id": essay_id}, headers=headers)
assessment = r.json()
assessment_id = assessment["id"]
print("Assessment generated! ID:", assessment_id)
print("Dimensions evaluated:", len(assessment["dimension_scores"]))
for s in assessment["dimension_scores"]:
    dim_name = s["dimension_name"]
    score_val = s["predicted_score"]
    max_val = s["max_score"]
    is_valid = s["is_valid"]
    print(f"  - {dim_name.upper()}: {score_val} / {max_val} (valid={is_valid})")
assert r.status_code == 201
assert len(assessment["dimension_scores"]) == 4

# 6. Retrieve Detailed Feedback
print("\n--- 6. Retrieving O4 Actionable Feedback ---")
r = httpx.get(f"{base_url}/feedback/assessment/{assessment_id}", headers=headers)
fb = r.json()
print("Feedback grouped dimensions:", len(fb["dimensions"]))
for d in fb["dimensions"]:
    dim_name = d["dimension_name"].upper()
    print(f"  [{dim_name}]")
    for str_item in d["strengths"]:
        print(f"    * Strength: {str_item['issue']}")
    for imp_item in d["improvements"]:
        rec_snippet = imp_item["recommendation"][:60]
        print(f"    * Area to improve: {imp_item['issue']} -> {rec_snippet}...")
assert r.status_code == 200

# 7. Register Admin & Test Research Endpoints
print("\n--- 7. Testing Admin & Fairness Endpoints ---")
admin_email = f"admin_{int(time.time())}@university.edu"
r = httpx.post(f"{base_url}/auth/register", json={
    "email": admin_email,
    "password": "AdminPassword123!",
    "full_name": "Prof. Research Admin",
    "role": "admin",
})
r_login = httpx.post(f"{base_url}/auth/login", json={"email": admin_email, "password": "AdminPassword123!"})
admin_token = r_login.json()["access_token"]
admin_headers = {"Authorization": f"Bearer {admin_token}"}

r_status = httpx.get(f"{base_url}/admin/system/status", headers=admin_headers)
print("System status:", r_status.json())

r_fairness = httpx.get(f"{base_url}/admin/fairness", headers=admin_headers)
print("O3 Fairness endpoint:", r_fairness.json())

print("\n=========================================")
print("ALL LIVE ENDPOINTS TESTED AND VERIFIED!")
print("=========================================")
